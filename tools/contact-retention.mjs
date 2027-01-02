// AWS CLI v2. Sin --apply solo calcula cantidades. No lee los mensajes ni sus destinatarios.
import { execFileSync } from 'node:child_process';
import { pathToFileURL } from 'node:url';
import { contactExpiresAt } from '../backend/contact/src/handler.mjs';

function dynamo(operation, input) {
  const output = execFileSync('aws', ['dynamodb', operation, '--no-paginate', '--no-cli-pager',
    '--output', 'json', '--cli-input-json', JSON.stringify(input)], { encoding: 'utf8' });
  return JSON.parse(output || '{}');
}

export function backfill(apply = false, run = dynamo) {
  const TableName = 'pati-contact';
  let cursor;
  const totals = { eligible: 0, updated: 0, invalid: 0 };
  do {
    const result = run('scan', {
      TableName, Limit: 100, ExclusiveStartKey: cursor,
      ProjectionExpression: 'pk, createdAt',
      FilterExpression: 'begins_with(pk, :prefix) AND attribute_not_exists(expiresAt)',
      ExpressionAttributeValues: { ':prefix': { S: 'msg#' } },
    });
    for (const { pk, createdAt } of result.Items) {
      if (!pk?.S?.startsWith('msg#')) continue;
      const date = new Date(createdAt?.S);
      if (!Number.isFinite(date.getTime()) || date.toISOString() !== createdAt.S) {
        totals.invalid++;
        continue;
      }
      totals.eligible++;
      if (!apply) continue;
      run('update-item', {
        TableName, Key: { pk },
        UpdateExpression: 'SET expiresAt = :expiry',
        ConditionExpression: 'createdAt = :created AND attribute_not_exists(expiresAt)',
        ExpressionAttributeValues: {
          ':created': createdAt, ':expiry': { N: String(contactExpiresAt(createdAt.S)) },
        },
      });
      totals.updated++;
    }
    cursor = result.LastEvaluatedKey;
  } while (cursor && Object.keys(cursor).length);
  return totals;
}

if (process.argv[1] && pathToFileURL(process.argv[1]).href === import.meta.url) {
  const args = process.argv.slice(2);
  if (args.length && (args.length !== 1 || args[0] !== '--apply')) {
    throw new Error('Uso: node tools/contact-retention.mjs [--apply]');
  }
  console.log(backfill(args[0] === '--apply'));
}

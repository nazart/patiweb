import { test } from 'node:test';
import assert from 'node:assert/strict';
import { backfill } from '../../../tools/contact-retention.mjs';

test('histórico paginado sin tocar reclamos, filas con fecha inválida ni registros modificados', () => {
  const writes = [];
  const createdAt = { S: '2024-02-29T10:00:00.000Z' };
  const run = (operation, input) => {
    if (operation === 'update-item') return writes.push(input);
    assert.equal(operation, 'scan');
    assert.match(input.FilterExpression, /attribute_not_exists\(expiresAt\)/);
    if (!input.ExclusiveStartKey) return { Items: [], LastEvaluatedKey: { pk: { S: 'msg#a' } } };
    return { Items: [
      { pk: { S: 'msg#b' }, createdAt },
      { pk: { S: 'msg#c' } },
      { pk: { S: 'claim#d' }, createdAt },
    ] };
  };
  assert.deepEqual(backfill(false, run), { eligible: 1, updated: 0, invalid: 1 });
  assert.equal(writes.length, 0);
  assert.deepEqual(backfill(true, run), { eligible: 1, updated: 1, invalid: 1 });
  assert.equal(writes.length, 1);
  assert.equal(writes[0].Key.pk.S, 'msg#b');
  assert.match(writes[0].ConditionExpression, /attribute_not_exists\(expiresAt\)/);
  assert.equal(Number(writes[0].ExpressionAttributeValues[':expiry'].N), Date.parse('2025-02-28T10:00:00Z') / 1000);
});

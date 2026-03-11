export async function fetchItems() {
  const res = await fetch('/api/items')
  return res.json()
}

export async function createItem(name) {
  const res = await fetch('/api/items', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ name }),
  })
  return res.json()
}

export async function deleteItem(id) {
  await fetch(`/api/items/${id}`, { method: 'DELETE' })
}

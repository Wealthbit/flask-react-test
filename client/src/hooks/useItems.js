import { useState, useEffect } from 'react'
import * as api from '../api/items'

export function useItems() {
  const [items, setItems] = useState([])

  const refresh = async () => {
    setItems(await api.fetchItems())
  }

  useEffect(() => {
    refresh()
  }, [])

  const addItem = async (name) => {
    await api.createItem(name)
    await refresh()
  }

  const deleteItem = async (id) => {
    await api.deleteItem(id)
    await refresh()
  }

  return { items, addItem, deleteItem }
}

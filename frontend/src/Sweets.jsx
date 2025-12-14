import { useEffect, useState } from 'react'

export default function Sweets({ token }) {
  const [sweets, setSweets] = useState([])

  async function loadSweets() {
    const res = await fetch('http://localhost:8000/api/sweets', {
      headers: {
        Authorization: `Bearer ${token}`
      }
    })
    const data = await res.json()
    setSweets(data)
  }

  async function purchase(id) {
    await fetch(`http://localhost:8000/api/sweets/${id}/purchase`, {
      method: 'POST',
      headers: {
        Authorization: `Bearer ${token}`
      }
    })
    loadSweets()
  }

  useEffect(() => {
    loadSweets()
  }, [])

  return (
    <div>
      <h2>Available Sweets</h2>
      {sweets.map(s => (
        <div key={s.id}>
          <b>{s.name}</b> — ₹{s.price} — Stock: {s.quantity}
          <button disabled={s.quantity === 0} onClick={() => purchase(s.id)}>
            Purchase
          </button>
        </div>
      ))}
    </div>
  )
}

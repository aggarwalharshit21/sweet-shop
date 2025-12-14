import { useState } from 'react'

export default function Login({ setToken }) {
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')

  async function login() {
    try {
      const res = await fetch('http://127.0.0.1:8000/api/auth/login', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({ email, password })
      })

      const data = await res.json()
      console.log('LOGIN RESPONSE:', data)

      if (!res.ok) {
        alert(data.detail || 'Login failed')
        return
      }

      localStorage.setItem('token', data.access_token)
      setToken(data.access_token)
    } catch (err) {
      console.error(err)
      alert('Backend not reachable')
    }
  }

  return (
    <div>
      <h2>Login</h2>
      <input
        placeholder="Email"
        value={email}
        onChange={e => setEmail(e.target.value)}
      />
      <input
        type="password"
        placeholder="Password"
        value={password}
        onChange={e => setPassword(e.target.value)}
      />
      <button onClick={login}>Login</button>
    </div>
  )
}

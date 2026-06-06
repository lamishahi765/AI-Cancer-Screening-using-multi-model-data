import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import api from "../services/api"

export default function Login() {

  const navigate = useNavigate()

  const [form, setForm] = useState({
    email: '',
    password: '',
  })

  const [loading, setLoading] = useState(false)

  const handleSubmit = async (e) => {

    e.preventDefault()

    setLoading(true)

    try {

      const res = await api.post(
        '/login',
        form
      )

      console.log(res.data)

      // SAVE TOKEN
      localStorage.setItem(
        'token',
        res.data.access_token
      )

      // SAVE USER
      localStorage.setItem(
        'user',
        JSON.stringify(res.data.user)
      )

      alert('Login Successful')

      navigate('/dashboard')

    } catch (err) {

      console.log(err)

      alert(
        err.response?.data?.detail ||
        err.response?.data?.error ||
        'Login Failed'
      )

    } finally {

      setLoading(false)
    }
  }

  return (

    <div className="min-h-screen flex items-center justify-center bg-[#050816]">

      <form
        onSubmit={handleSubmit}
        className="bg-[#111827] p-10 rounded-2xl w-[400px] shadow-2xl"
      >

        <h2 className="text-3xl font-bold mb-8 text-center text-white">
          Login
        </h2>

        <input
          type="email"
          placeholder="Email"
          className="w-full mb-4 p-3 rounded bg-black text-white border border-gray-700"
          onChange={(e) =>
            setForm({
              ...form,
              email: e.target.value
            })
          }
        />

        <input
          type="password"
          placeholder="Password"
          className="w-full mb-6 p-3 rounded bg-black text-white border border-gray-700"
          onChange={(e) =>
            setForm({
              ...form,
              password: e.target.value
            })
          }
        />

        <button
          type="submit"
          disabled={loading}
          className="w-full bg-cyan-500 hover:bg-cyan-600 transition-all duration-300 p-3 rounded-xl text-white font-semibold"
        >
          {
            loading
              ? 'Logging in...'
              : 'Login'
          }
        </button>

      </form>

    </div>
  )
}
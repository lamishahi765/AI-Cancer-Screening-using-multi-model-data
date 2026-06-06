import { BrowserRouter, Routes, Route } from 'react-router-dom'

import { Toaster } from 'react-hot-toast'

import Home from './pages/Home'
import Login from './pages/Login'
import Register from './pages/Register'
import Dashboard from './pages/Dashboard'

import ProtectedRoute from './routes/ProtectedRoute'

export default function App() {

  return (

    <BrowserRouter>

      {/* TOAST NOTIFICATIONS */}

      <Toaster
        position="top-right"
        reverseOrder={false}
      />

      {/* ROUTES */}

      <Routes>

        <Route
          path="/"
          element={<Home />}
        />

        <Route
          path="/login"
          element={<Login />}
        />

        <Route
          path="/register"
          element={<Register />}
        />

        <Route
          path="/dashboard"
          element={
            <ProtectedRoute>
              <Dashboard />
            </ProtectedRoute>
          }
        />

      </Routes>

    </BrowserRouter>
  )
}
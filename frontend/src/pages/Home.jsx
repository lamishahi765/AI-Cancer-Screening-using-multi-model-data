import Hero3D from '../three/Hero3D'
import { motion } from 'framer-motion'
import { Link } from 'react-router-dom'

export default function Home() {
  return (
    <div className="min-h-screen bg-black text-white overflow-hidden">
      <Hero3D />

      <div className="absolute inset-0 flex flex-col items-center justify-center z-10">
        <motion.h1
          initial={{ opacity: 0, y: -40 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 1 }}
          className="text-6xl font-bold text-center"
        >
          AI Cancer Screening
        </motion.h1>

        <p className="mt-6 text-xl text-center max-w-3xl px-4 text-gray-300">
          Multi-Modal AI-Based Early Cancer Detection Platform
        </p>

        <div className="flex gap-4 mt-8">
          <Link
            to="/login"
            className="bg-cyan-500 hover:bg-cyan-600 px-8 py-3 rounded-xl"
          >
            Login
          </Link>

          <Link
            to="/register"
            className="border border-cyan-400 px-8 py-3 rounded-xl"
          >
            Register
          </Link>
        </div>
      </div>
    </div>
  )
}
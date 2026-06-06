import { Canvas } from '@react-three/fiber'
import { OrbitControls, Sphere } from '@react-three/drei'

export default function Hero3D() {
  return (
    <div className="absolute inset-0">
      <Canvas>
        <ambientLight intensity={1.5} />

        <directionalLight position={[2, 2, 2]} />

        <Sphere args={[1, 100, 200]} scale={2.5}>
          <meshStandardMaterial
            color="#00ffff"
            wireframe
          />
        </Sphere>

        <OrbitControls autoRotate />
      </Canvas>
    </div>
  )
}
import { Canvas, useFrame } from "@react-three/fiber"

import {
  OrbitControls,
  Sphere,
  Stars,
  Float,
} from "@react-three/drei"

import { useRef } from "react"

function BrainCore() {

  const meshRef = useRef()

  useFrame(() => {

    if (meshRef.current) {

      meshRef.current.rotation.y += 0.004

      meshRef.current.rotation.x += 0.001
    }
  })

  return (

    <Float
      speed={2}
      rotationIntensity={1}
      floatIntensity={2}
    >

      <Sphere
        ref={meshRef}
        args={[2, 128, 128]}
      >

        <meshStandardMaterial
          color="#00ffff"
          emissive="#00ffff"
          emissiveIntensity={1}
          wireframe
        />

      </Sphere>

    </Float>
  )
}

function TumorHotspot() {

  return (

    <mesh position={[0.7, 0.4, 1.5]}>

      <sphereGeometry args={[0.15, 32, 32]} />

      <meshStandardMaterial
        color="red"
        emissive="red"
        emissiveIntensity={5}
      />

    </mesh>
  )
}

export default function BrainViewer() {

  return (

    <div className="w-full h-[500px] rounded-3xl overflow-hidden">

      <Canvas camera={{ position: [0, 0, 6] }}>

        {/* LIGHTING */}

        <ambientLight intensity={1.5} />

        <directionalLight
          position={[5, 5, 5]}
          intensity={2}
        />

        <pointLight
          position={[-5, -5, -5]}
          intensity={2}
          color="#00ffff"
        />

        {/* STARS */}

        <Stars
          radius={100}
          depth={50}
          count={3000}
          factor={4}
          fade
        />

        {/* BRAIN */}

        <BrainCore />

        {/* AI TUMOR HOTSPOT */}

        <TumorHotspot />

        {/* CONTROLS */}

        <OrbitControls
          autoRotate
          autoRotateSpeed={1.5}
        />

      </Canvas>

    </div>
  )
}
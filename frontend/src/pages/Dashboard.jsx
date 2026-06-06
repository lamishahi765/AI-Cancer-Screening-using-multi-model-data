import { useEffect, useState } from "react"

import { motion } from "framer-motion"

import BrainViewer from "../components/BrainViewer"

import {
  Activity,
  Brain,
  ShieldAlert,
  UploadCloud,
  AlertTriangle,
  FileText,
  Sparkles,
  User,
  Stethoscope,
} from "lucide-react"

import api from "../services/api"

import jsPDF from "jspdf"

import {
  AreaChart,
  Area,
  XAxis,
  YAxis,
  Tooltip,
  ResponsiveContainer,
} from "recharts"

const chartData = [
  { day: "Mon", risk: 20 },
  { day: "Tue", risk: 35 },
  { day: "Wed", risk: 25 },
  { day: "Thu", risk: 65 },
  { day: "Fri", risk: 40 },
  { day: "Sat", risk: 80 },
]

export default function Dashboard() {

  // ====================================
  // STATES
  // ====================================

  const [loading, setLoading] =
    useState(false)

  const [progress, setProgress] =
    useState(0)

  const [prediction, setPrediction] =
    useState(null)

  const [selectedImage, setSelectedImage] =
    useState(null)

  const [file, setFile] =
    useState(null)

  const [heatmap, setHeatmap] =
    useState(null)

  const [dragActive, setDragActive] =
    useState(false)

  const [cancerType, setCancerType] =
    useState("brain")

  const [stats, setStats] =
    useState({
      total_scans: 0,
      ai_predictions: 0,
      high_risk_cases: 0,
      low_risk_cases: 0,
    })

  // ====================================
  // PATIENT DATA
  // ====================================

  const [patient, setPatient] =
    useState({

      patient_name: "",

      age: "",

      gender: "Male",

      smoking: "No",

      headache: false,

      nausea: false,

      seizures: false,

      dizziness: false,

      memory_loss: false,
    })

  // ====================================
  // FETCH DASHBOARD STATS
  // ====================================

  useEffect(() => {

    fetchStats()

  }, [])

  const fetchStats = async () => {

    try {

      const token =
        localStorage.getItem("token")

      const res = await api.get(
        "/dashboard-stats",
        {
          headers: {
            Authorization:
              `Bearer ${token}`,
          },
        }
      )

      setStats(res.data)

    } catch (err) {

      console.log(err)
    }
  }

  // ====================================
  // IMAGE CHANGE
  // ====================================

  const handleImageChange = (e) => {

    const selectedFile =
      e.target.files[0]

    if (!selectedFile) return

    setFile(selectedFile)

    setSelectedImage(
      URL.createObjectURL(selectedFile)
    )
  }

  // ====================================
  // AI ANALYSIS
  // ====================================

  const handlePrediction = async () => {

    if (!file) {

      alert("Please upload medical scan")

      return
    }

    setLoading(true)

    setProgress(0)

    const interval = setInterval(() => {

      setProgress(prev => {

        if (prev >= 90) {

          return 90
        }

        return prev + 10
      })

    }, 300)

    try {

      // ====================================
      // FORM DATA
      // ====================================

      const formData =
        new FormData()

      formData.append(
        "file",
        file
      )

      Object.entries(patient)
        .forEach(([key, value]) => {

          formData.append(
            key,
            value
          )
        })

      // ====================================
      // DYNAMIC API
      // ====================================

      const predictionEndpoint =

        cancerType === "lung"

          ? "/predict-lung-cancer"

          : "/multimodal-analysis"

      const res = await api.post(
        predictionEndpoint,
        formData,
        {
          headers: {
            "Content-Type":
              "multipart/form-data",
          },
        }
      )

      // ====================================
      // HEATMAP API
      // ====================================

      const heatmapForm =
        new FormData()

      heatmapForm.append(
        "file",
        file
      )

      const heatmapEndpoint =

        cancerType === "lung"

          ? "/generate-lung-heatmap"

          : "/generate-heatmap"

      const heatmapRes =
        await api.post(
          heatmapEndpoint,
          heatmapForm,
          {
            headers: {
              "Content-Type":
                "multipart/form-data",
            },
          }
        )

      setHeatmap(
        `http://127.0.0.1:8000/${heatmapRes.data.heatmap}`
      )

      // ====================================
      // SET RESULTS
      // ====================================

      setPrediction({

        predicted_type:
          res.data.prediction,

        confidence:
          res.data.confidence,

        risk:
          res.data.risk,

        fusion_score:
          res.data.fusion_score,

        recommendation:
          res.data.recommendation,

        report:
          res.data.report,
      })

      setProgress(100)

      clearInterval(interval)

    } catch (err) {

      console.log(err)

      alert(
        "AI Screening Failed"
      )

    } finally {

      setLoading(false)
    }
  }

  // ====================================
  // DOWNLOAD PDF REPORT
  // ====================================

  const downloadReport = () => {

    const doc = new jsPDF()

    doc.setFontSize(18)

    doc.text(
      "AI Medical Report",
      20,
      20
    )

    doc.setFontSize(12)

    const splitText =
      doc.splitTextToSize(
        prediction?.report || "",
        170
      )

    doc.text(
      splitText,
      20,
      40
    )

    doc.save(
      "AI_Medical_Report.pdf"
    )
  }

  return (

    <div className="min-h-screen bg-[#050816] text-white">

      {/* HEADER */}

      <div className="p-8 flex justify-between items-center border-b border-cyan-500/20">

        <div>

          <h1 className="text-5xl font-bold bg-gradient-to-r from-cyan-400 to-blue-500 bg-clip-text text-transparent">

            AI Cancer Dashboard

          </h1>

          <p className="text-gray-400 mt-2">

            Multi-Cancer Multi-Modal AI Screening Platform

          </p>

          <div className="mt-4 inline-block bg-cyan-500/20 text-cyan-300 px-4 py-2 rounded-xl">

            Current Mode:

            {
              cancerType === "lung"
                ? " Lung Cancer AI"
                : " Brain Cancer AI"
            }

          </div>

        </div>

        <button
          className="bg-cyan-500 hover:bg-cyan-600 px-6 py-3 rounded-xl"
          onClick={() => {

            localStorage.clear()

            window.location.href =
              "/login"
          }}
        >
          Logout
        </button>

      </div>

      {/* STATS */}

      <div className="grid grid-cols-1 md:grid-cols-4 gap-6 p-8">

        <Card
          icon={<Activity size={40} />}
          value={stats.total_scans}
          label="Total Scans"
        />

        <Card
          icon={<Brain size={40} />}
          value={stats.ai_predictions}
          label="AI Predictions"
        />

        <Card
          icon={<AlertTriangle size={40} />}
          value={stats.high_risk_cases}
          label="High Risk"
        />

        <Card
          icon={<ShieldAlert size={40} />}
          value={stats.low_risk_cases}
          label="Low Risk"
        />

      </div>

      {/* MAIN */}

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-8 px-8 pb-8">

        {/* LEFT */}

        <div className="space-y-8">

          {/* UPLOAD */}

          <motion.div
            whileHover={{ scale: 1.01 }}
            className="bg-[#111827] p-8 rounded-3xl border border-cyan-500"
          >

            {/* CANCER SWITCHER */}

            <div className="mb-6">

              <label className="block mb-3 text-xl font-bold">

                Select Cancer Type

              </label>

              <select
                value={cancerType}
                onChange={(e) =>
                  setCancerType(e.target.value)
                }
                className="bg-black p-4 rounded-xl w-full"
              >

                <option value="brain">
                  Brain Cancer
                </option>

                <option value="lung">
                  Lung Cancer
                </option>

              </select>

            </div>

            {/* DRAG DROP */}

            <div
              onDragEnter={() =>
                setDragActive(true)
              }

              onDragLeave={() =>
                setDragActive(false)
              }

              onDragOver={(e) =>
                e.preventDefault()
              }

              onDrop={(e) => {

                e.preventDefault()

                setDragActive(false)

                const droppedFile =
                  e.dataTransfer.files[0]

                setFile(droppedFile)

                setSelectedImage(
                  URL.createObjectURL(
                    droppedFile
                  )
                )
              }}

              className={`border-2 border-dashed rounded-3xl p-10 text-center ${
                dragActive
                  ? "border-cyan-400 bg-cyan-500/10"
                  : "border-gray-600"
              }`}
            >

              <UploadCloud
                size={60}
                className="mx-auto"
              />

              <p className="mt-4 text-xl">

                {
                  cancerType === "lung"
                    ? "Upload Lung CT Scan"
                    : "Upload Brain MRI Scan"
                }

              </p>

              <input
                type="file"
                onChange={handleImageChange}
                className="mt-6"
              />

            </div>

            {/* IMAGE */}

            {
              selectedImage && (

                <img
                  src={selectedImage}
                  alt="preview"
                  className="mt-6 rounded-2xl h-72 w-full object-cover"
                />
              )
            }

            {/* PATIENT INFO */}

            <div className="mt-8">

              <div className="flex items-center gap-3 mb-4">

                <User />

                <h2 className="text-2xl">

                  Patient Information

                </h2>

              </div>

              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">

                <input
                  type="text"
                  placeholder="Patient Name"
                  value={patient.patient_name}
                  onChange={(e) =>
                    setPatient({
                      ...patient,
                      patient_name:
                        e.target.value,
                    })
                  }
                  className="bg-black p-4 rounded-xl"
                />

                <input
                  type="number"
                  placeholder="Age"
                  value={patient.age}
                  onChange={(e) =>
                    setPatient({
                      ...patient,
                      age:
                        e.target.value,
                    })
                  }
                  className="bg-black p-4 rounded-xl"
                />

                <select
                  value={patient.gender}
                  onChange={(e) =>
                    setPatient({
                      ...patient,
                      gender:
                        e.target.value,
                    })
                  }
                  className="bg-black p-4 rounded-xl"
                >

                  <option>
                    Male
                  </option>

                  <option>
                    Female
                  </option>

                </select>

                <select
                  value={patient.smoking}
                  onChange={(e) =>
                    setPatient({
                      ...patient,
                      smoking:
                        e.target.value,
                    })
                  }
                  className="bg-black p-4 rounded-xl"
                >

                  <option>
                    No
                  </option>

                  <option>
                    Yes
                  </option>

                </select>

              </div>

            </div>

            {/* SYMPTOMS */}

            <div className="mt-8">

              <div className="flex items-center gap-3 mb-4">

                <Stethoscope />

                <h2 className="text-2xl">

                  Symptoms

                </h2>

              </div>

              <div className="grid grid-cols-2 gap-4">

                {
                  [
                    "headache",
                    "nausea",
                    "seizures",
                    "dizziness",
                    "memory_loss",
                  ].map((symptom) => (

                    <label
                      key={symptom}
                      className="bg-black p-4 rounded-xl flex gap-3 capitalize"
                    >

                      <input
                        type="checkbox"
                        checked={
                          patient[symptom]
                        }
                        onChange={(e) =>
                          setPatient({
                            ...patient,
                            [symptom]:
                              e.target.checked,
                          })
                        }
                      />

                      {symptom.replace(
                        "_",
                        " "
                      )}

                    </label>
                  ))
                }

              </div>

            </div>

            {/* BUTTON */}

            <button
              onClick={handlePrediction}
              className="mt-8 bg-cyan-500 hover:bg-cyan-600 px-8 py-4 rounded-xl w-full text-xl font-bold"
            >

              Start AI Screening

            </button>

          </motion.div>

          {/* GRAPH */}

          <motion.div
            whileHover={{ scale: 1.01 }}
            className="bg-[#111827] p-8 rounded-3xl"
          >

            <h2 className="text-3xl font-bold mb-6">

              AI Risk Analytics

            </h2>

            <ResponsiveContainer
              width="100%"
              height={300}
            >

              <AreaChart data={chartData}>

                <XAxis dataKey="day" />

                <YAxis />

                <Tooltip />

                <Area
                  type="monotone"
                  dataKey="risk"
                  stroke="#00ffff"
                  fill="#00ffff"
                />

              </AreaChart>

            </ResponsiveContainer>

          </motion.div>

        </div>

        {/* RIGHT */}

        <div className="space-y-8">

          {/* VIEWER */}

          <motion.div
            whileHover={{ scale: 1.01 }}
            className="bg-[#111827] p-8 rounded-3xl"
          >

            <h2 className="text-3xl font-bold mb-4">

              {
                cancerType === "lung"
                  ? "3D Lung Viewer"
                  : "3D Brain Viewer"
              }

            </h2>

            <BrainViewer />

          </motion.div>

          {/* RESULTS */}

          <motion.div
            whileHover={{ scale: 1.01 }}
            className="bg-[#111827] p-8 rounded-3xl"
          >

            <h2 className="text-3xl font-bold mb-6">

              AI Prediction

            </h2>

            {
              loading ? (

                <div>

                  <div className="w-24 h-24 border-4 border-cyan-500 border-t-transparent rounded-full animate-spin mx-auto"></div>

                  <p className="text-center mt-6">

                    {
                      cancerType === "lung"
                        ? "AI Processing Lung CT Scan..."
                        : "AI Processing Brain MRI..."
                    }

                  </p>

                  <div className="w-full bg-gray-700 h-4 rounded-full mt-6">

                    <motion.div
                      animate={{
                        width:
                          `${progress}%`
                      }}
                      className="bg-cyan-500 h-4 rounded-full"
                    />

                  </div>

                </div>

              ) : prediction ? (

                <div className="space-y-6">

                  <InfoCard
                    title={
                      cancerType === "lung"
                        ? "Predicted Lung Cancer"
                        : "Predicted Brain Tumor"
                    }
                    value={
                      prediction.predicted_type
                    }
                  />

                  <InfoCard
                    title="Confidence"
                    value={`${prediction.confidence}%`}
                  />

                  <InfoCard
                    title="Risk Level"
                    value={
                      prediction.risk
                    }
                  />

                  <InfoCard
                    title="Fusion Score"
                    value={`${prediction.fusion_score}%`}
                  />

                  <InfoCard
                    title="Recommendation"
                    value={
                      prediction.recommendation
                    }
                  />

                  {/* HEATMAP */}

                  {
                    heatmap && (

                      <div className="bg-black p-6 rounded-2xl">

                        <h2 className="text-2xl mb-4">

                          AI Heatmap

                        </h2>

                        <img
                          src={heatmap}
                          alt="heatmap"
                          className="rounded-xl w-full"
                        />

                      </div>
                    )
                  }

                  {/* REPORT */}

                  <div className="bg-black p-6 rounded-2xl">

                    <div className="flex items-center gap-3 mb-4">

                      <FileText />

                      <h2 className="text-2xl">

                        AI Medical Report

                      </h2>

                    </div>

                    <pre className="whitespace-pre-wrap text-gray-300">

                      {prediction.report}

                    </pre>

                    <button
                      onClick={downloadReport}
                      className="mt-6 bg-green-500 hover:bg-green-600 px-6 py-3 rounded-xl"
                    >

                      Download PDF Report

                    </button>

                  </div>

                </div>

              ) : (

                <div className="text-center text-gray-400">

                  <Sparkles
                    size={60}
                    className="mx-auto mb-4"
                  />

                  Upload medical scan to begin AI screening

                </div>
              )
            }

          </motion.div>

        </div>

      </div>

    </div>
  )
}

// ====================================
// CARD
// ====================================

function Card({
  icon,
  value,
  label,
}) {

  return (

    <motion.div
      whileHover={{ scale: 1.05 }}
      className="bg-[#111827] p-6 rounded-3xl"
    >

      {icon}

      <h2 className="text-4xl mt-4 font-bold">

        {value}

      </h2>

      <p className="text-gray-400">

        {label}

      </p>

    </motion.div>
  )
}

// ====================================
// INFO CARD
// ====================================

function InfoCard({
  title,
  value,
}) {

  return (

    <div className="bg-black p-6 rounded-2xl">

      <p className="text-gray-400">

        {title}

      </p>

      <h2 className="text-2xl font-bold mt-2 break-words">

        {value}

      </h2>

    </div>
  )
}
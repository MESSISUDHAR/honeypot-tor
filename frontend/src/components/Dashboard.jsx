import React, { useState, useEffect } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import axios from 'axios'
import NodeMap from './NodeMap'
import Timeline from './Timeline'
import CandidateTable from './CandidateTable'

function Dashboard() {
  const { caseId } = useParams()
  const navigate = useNavigate()
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    if (caseId) {
      fetchResults(caseId)
    }
  }, [caseId])

  const fetchResults = async (id) => {
    setLoading(true)
    setError(null)
    try {
      const response = await axios.get(`/api/results/${id}`)
      setResult(response.data)
    } catch (err) {
      setError(err.message || 'Failed to load results')
      console.error('Error fetching results:', err)
    } finally {
      setLoading(false)
    }
  }

  const handleExportPDF = async () => {
    if (!caseId) return
    
    try {
      const response = await axios.get(`/api/report/${caseId}`, {
        responseType: 'blob'
      })
      
      const url = window.URL.createObjectURL(new Blob([response.data]))
      const link = document.createElement('a')
      link.href = url
      link.setAttribute('download', `tor-trace-report-${caseId}.pdf`)
      document.body.appendChild(link)
      link.click()
      link.remove()
    } catch (err) {
      console.error('Error exporting PDF:', err)
      alert('Failed to export PDF')
    }
  }

  const handleDownloadJSON = () => {
    if (!result) return
    
    const dataStr = JSON.stringify(result, null, 2)
    const dataBlob = new Blob([dataStr], { type: 'application/json' })
    const url = window.URL.createObjectURL(dataBlob)
    const link = document.createElement('a')
    link.href = url
    link.setAttribute('download', `tor-trace-${caseId || 'results'}.json`)
    document.body.appendChild(link)
    link.click()
    link.remove()
  }

  const handleGenerateNew = () => {
    navigate('/')
  }

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto mb-4"></div>
          <p className="text-gray-600">Loading results...</p>
        </div>
      </div>
    )
  }

  if (error) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-center">
          <p className="text-red-600 mb-4">Error: {error}</p>
          <button
            onClick={handleGenerateNew}
            className="bg-blue-600 hover:bg-blue-700 text-white font-bold py-2 px-4 rounded"
          >
            Generate New Test Case
          </button>
        </div>
      </div>
    )
  }

  if (!result) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-center">
          <p className="text-gray-600 mb-4">No results found</p>
          <button
            onClick={handleGenerateNew}
            className="bg-blue-600 hover:bg-blue-700 text-white font-bold py-2 px-4 rounded"
          >
            Generate New Test Case
          </button>
        </div>
      </div>
    )
  }

  return (
    <div className="min-h-screen bg-gray-50 p-4">
      {/* Header */}
      <div className="bg-white rounded-lg shadow-md p-4 mb-4">
        <div className="flex justify-between items-center">
          <div>
            <h1 className="text-2xl font-bold text-gray-900">TOR-TRACE Dashboard</h1>
            <p className="text-sm text-gray-600">
              Case ID: {result.case_id} | Target: {result.target}
            </p>
            <p className="text-sm text-gray-600">
              Total Candidates: {result.candidates?.length || 0} | 
              Analysis Time: {result.metadata?.analysis_time || 'N/A'}
            </p>
          </div>
          <div className="flex gap-2">
            <button
              onClick={handleExportPDF}
              className="bg-green-600 hover:bg-green-700 text-white font-bold py-2 px-4 rounded"
            >
              Export PDF
            </button>
            <button
              onClick={handleDownloadJSON}
              className="bg-gray-600 hover:bg-gray-700 text-white font-bold py-2 px-4 rounded"
            >
              Download JSON
            </button>
            <button
              onClick={handleGenerateNew}
              className="bg-blue-600 hover:bg-blue-700 text-white font-bold py-2 px-4 rounded"
            >
              New Case
            </button>
          </div>
        </div>
      </div>

      {/* Main Content Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-4">
        {/* Left: Node Map */}
        <div className="lg:col-span-1">
          <div className="bg-white rounded-lg shadow-md p-4 h-full">
            <h2 className="text-xl font-semibold text-gray-800 mb-4">Network Graph</h2>
            <NodeMap result={result} />
          </div>
        </div>

        {/* Middle: Timeline */}
        <div className="lg:col-span-1">
          <div className="bg-white rounded-lg shadow-md p-4 h-full">
            <h2 className="text-xl font-semibold text-gray-800 mb-4">Timeline</h2>
            <Timeline timeline={result.timeline || []} />
          </div>
        </div>

        {/* Right: Candidate Table */}
        <div className="lg:col-span-1">
          <div className="bg-white rounded-lg shadow-md p-4 h-full">
            <h2 className="text-xl font-semibold text-gray-800 mb-4">Candidate Origin IPs</h2>
            <CandidateTable candidates={result.candidates || []} />
          </div>
        </div>
      </div>
    </div>
  )
}

export default Dashboard


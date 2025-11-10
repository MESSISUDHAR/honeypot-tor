import React, { useState } from 'react'
import axios from 'axios'
import { useNavigate } from 'react-router-dom'

function Landing() {
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)
  const navigate = useNavigate()

  const handleGenerateTestCase = async () => {
    setLoading(true)
    setError(null)

    try {
      const response = await axios.post('/api/generate_testcase', {
        use_demo_data: true
      })

      if (response.data.case_id) {
        navigate(`/dashboard/${response.data.case_id}`)
      }
    } catch (err) {
      setError(err.message || 'Failed to generate test case')
      console.error('Error generating test case:', err)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 flex items-center justify-center px-4">
      <div className="max-w-4xl w-full text-center">
        <h1 className="text-5xl font-bold text-gray-900 mb-4">
          TOR-TRACE
        </h1>
        <p className="text-xl text-gray-700 mb-2">
          Honeypot-aware Correlation Dashboard
        </p>
        <p className="text-sm text-gray-600 mb-8">
          Ethical Demo - Timing and Traffic Pattern Correlation Analysis
        </p>

        <div className="bg-white rounded-lg shadow-xl p-8 mb-8">
          <h2 className="text-2xl font-semibold text-gray-800 mb-4">
            What is TOR-TRACE?
          </h2>
          <p className="text-gray-600 mb-6 text-left">
            TOR-TRACE is a demonstration tool that shows how timing and traffic pattern 
            correlation can identify probable origin IPs behind Tor flows. This tool is 
            designed for educational purposes and authorized ethical investigations only.
          </p>

          <div className="grid md:grid-cols-3 gap-4 mb-6 text-left">
            <div className="p-4 bg-blue-50 rounded-lg">
              <h3 className="font-semibold text-blue-900 mb-2">🔍 Correlation Analysis</h3>
              <p className="text-sm text-gray-700">
                Analyzes timing and volume patterns to correlate Tor flows with honeypot hits
              </p>
            </div>
            <div className="p-4 bg-green-50 rounded-lg">
              <h3 className="font-semibold text-green-900 mb-2">🤖 ML Detection</h3>
              <p className="text-sm text-gray-700">
                Uses IsolationForest to detect anomalous network patterns
              </p>
            </div>
            <div className="p-4 bg-purple-50 rounded-lg">
              <h3 className="font-semibold text-purple-900 mb-2">📊 Visualization</h3>
              <p className="text-sm text-gray-700">
                Interactive network graphs and timeline visualization
              </p>
            </div>
          </div>

          <button
            onClick={handleGenerateTestCase}
            disabled={loading}
            className="bg-blue-600 hover:bg-blue-700 text-white font-bold py-4 px-8 rounded-lg text-lg disabled:opacity-50 disabled:cursor-not-allowed transition-colors"
          >
            {loading ? 'Generating Test Case...' : 'Generate Test Case'}
          </button>

          {error && (
            <div className="mt-4 p-4 bg-red-100 border border-red-400 text-red-700 rounded">
              Error: {error}
            </div>
          )}
        </div>

        <div className="bg-yellow-50 border border-yellow-200 rounded-lg p-4 text-left">
          <p className="text-sm text-yellow-800">
            <strong>⚠️ Important:</strong> This is a demo tool for educational purposes only. 
            It does not break Tor's anonymity guarantees and should only be used in authorized, 
            ethical investigations. The correlation analysis provides probable matches based on 
            timing and behavior patterns, not definitive identifications.
          </p>
        </div>
      </div>
    </div>
  )
}

export default Landing


import React from 'react'

function CandidateTable({ candidates }) {
  if (!candidates || candidates.length === 0) {
    return (
      <div className="text-center text-gray-500 py-8">
        No candidates found
      </div>
    )
  }

  const getReasonColor = (reason) => {
    switch (reason) {
      case 'timing':
        return 'bg-blue-100 text-blue-800'
      case 'volume':
        return 'bg-green-100 text-green-800'
      case 'ML-suspicious':
        return 'bg-red-100 text-red-800'
      default:
        return 'bg-gray-100 text-gray-800'
    }
  }

  const getConfidenceColor = (confidence) => {
    if (confidence >= 0.7) return 'text-green-600 font-bold'
    if (confidence >= 0.4) return 'text-yellow-600 font-semibold'
    return 'text-red-600'
  }

  return (
    <div className="overflow-x-auto">
      <table className="min-w-full divide-y divide-gray-200">
        <thead className="bg-gray-50">
          <tr>
            <th className="px-4 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
              Rank
            </th>
            <th className="px-4 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
              Origin IP
            </th>
            <th className="px-4 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
              Confidence
            </th>
            <th className="px-4 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
              Timing
            </th>
            <th className="px-4 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
              Volume
            </th>
            <th className="px-4 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
              ML Score
            </th>
            <th className="px-4 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
              Reasons
            </th>
          </tr>
        </thead>
        <tbody className="bg-white divide-y divide-gray-200">
          {candidates.map((candidate, index) => (
            <tr key={index} className="hover:bg-gray-50">
              <td className="px-4 py-3 whitespace-nowrap text-sm font-medium text-gray-900">
                #{index + 1}
              </td>
              <td className="px-4 py-3 whitespace-nowrap text-sm font-mono text-gray-900">
                {candidate.origin_ip}
              </td>
              <td className={`px-4 py-3 whitespace-nowrap text-sm ${getConfidenceColor(candidate.confidence)}`}>
                {(candidate.confidence * 100).toFixed(1)}%
              </td>
              <td className="px-4 py-3 whitespace-nowrap text-sm text-gray-600">
                {candidate.timing_score.toFixed(2)}
              </td>
              <td className="px-4 py-3 whitespace-nowrap text-sm text-gray-600">
                {candidate.volume_score.toFixed(2)}
              </td>
              <td className="px-4 py-3 whitespace-nowrap text-sm text-gray-600">
                {candidate.ml_suspicious.toFixed(2)}
              </td>
              <td className="px-4 py-3 whitespace-nowrap">
                <div className="flex flex-wrap gap-1">
                  {candidate.reasons && candidate.reasons.map((reason, i) => (
                    <span
                      key={i}
                      className={`px-2 py-1 text-xs rounded-full ${getReasonColor(reason)}`}
                    >
                      {reason}
                    </span>
                  ))}
                </div>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}

export default CandidateTable



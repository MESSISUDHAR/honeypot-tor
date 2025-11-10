import React, { useState, useEffect } from 'react'

function Timeline({ timeline }) {
  const [currentTime, setCurrentTime] = useState(0)
  const [isPlaying, setIsPlaying] = useState(false)
  const [playbackSpeed, setPlaybackSpeed] = useState(1)

  useEffect(() => {
    if (!timeline || timeline.length === 0) return

    if (isPlaying) {
      const interval = setInterval(() => {
        setCurrentTime((prev) => {
          const maxTime = timeline[timeline.length - 1]?.timestamp || 0
          const minTime = timeline[0]?.timestamp || 0
          const duration = maxTime - minTime
          const nextTime = prev + (0.1 * playbackSpeed)
          
          if (nextTime >= duration) {
            setIsPlaying(false)
            return duration
          }
          return nextTime
        })
      }, 100)

      return () => clearInterval(interval)
    }
  }, [isPlaying, playbackSpeed, timeline])

  if (!timeline || timeline.length === 0) {
    return (
      <div className="text-center text-gray-500 py-8">
        No timeline data available
      </div>
    )
  }

  const minTime = timeline[0]?.timestamp || 0
  const maxTime = timeline[timeline.length - 1]?.timestamp || minTime + 1
  const duration = maxTime - minTime
  const progress = duration > 0 ? (currentTime / duration) * 100 : 0

  const visibleEvents = timeline.filter((event) => {
    const eventTime = event.timestamp - minTime
    return eventTime <= currentTime
  })

  const handlePlayPause = () => {
    setIsPlaying(!isPlaying)
  }

  const handleReset = () => {
    setCurrentTime(0)
    setIsPlaying(false)
  }

  const handleSeek = (e) => {
    const rect = e.currentTarget.getBoundingClientRect()
    const x = e.clientX - rect.left
    const percentage = x / rect.width
    setCurrentTime(percentage * duration)
  }

  return (
    <div className="space-y-4">
      {/* Timeline Slider */}
      <div className="relative">
        <div
          className="h-2 bg-gray-200 rounded-full cursor-pointer"
          onClick={handleSeek}
        >
          <div
            className="h-2 bg-blue-600 rounded-full transition-all"
            style={{ width: `${progress}%` }}
          />
        </div>
        <div
          className="absolute top-0 h-2 w-1 bg-blue-800 cursor-pointer"
          style={{ left: `${progress}%`, transform: 'translateX(-50%)' }}
        />
      </div>

      {/* Controls */}
      <div className="flex items-center justify-between">
        <div className="flex gap-2">
          <button
            onClick={handlePlayPause}
            className="bg-blue-600 hover:bg-blue-700 text-white px-4 py-2 rounded"
          >
            {isPlaying ? 'Pause' : 'Play'}
          </button>
          <button
            onClick={handleReset}
            className="bg-gray-600 hover:bg-gray-700 text-white px-4 py-2 rounded"
          >
            Reset
          </button>
        </div>
        <div className="flex items-center gap-2">
          <label className="text-sm text-gray-600">Speed:</label>
          <select
            value={playbackSpeed}
            onChange={(e) => setPlaybackSpeed(parseFloat(e.target.value))}
            className="border border-gray-300 rounded px-2 py-1"
          >
            <option value={0.5}>0.5x</option>
            <option value={1}>1x</option>
            <option value={2}>2x</option>
            <option value={5}>5x</option>
          </select>
        </div>
      </div>

      {/* Events List */}
      <div className="h-64 overflow-y-auto border border-gray-200 rounded p-2">
        {visibleEvents.map((event, index) => (
          <div
            key={index}
            className="mb-2 p-2 bg-blue-50 rounded border-l-4 border-blue-600"
          >
            <div className="flex justify-between items-center">
              <span className="text-sm font-semibold text-gray-800">
                {event.t}
              </span>
              <span className="text-xs text-gray-600">
                {event.size} bytes
              </span>
            </div>
            <div className="text-xs text-gray-600 mt-1">
              {event.event}
            </div>
          </div>
        ))}
      </div>

      {/* Stats */}
      <div className="text-sm text-gray-600">
        Events: {visibleEvents.length} / {timeline.length} | 
        Time: {(currentTime / (duration || 1) * 100).toFixed(1)}%
      </div>
    </div>
  )
}

export default Timeline



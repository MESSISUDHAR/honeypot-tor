import React from 'react'
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom'
import Dashboard from './components/Dashboard'
import Landing from './components/Landing'
import './App.css'

function App() {
  return (
    <Router>
      <div className="App min-h-screen bg-gray-50">
        <Routes>
          <Route path="/" element={<Landing />} />
          <Route path="/dashboard" element={<Dashboard />} />
          <Route path="/dashboard/:caseId" element={<Dashboard />} />
        </Routes>
        
        {/* Footer with ethical notice */}
        <footer className="bg-gray-800 text-white text-center py-4 mt-auto">
          <p className="text-sm">
            ⚠️ <strong>Ethical Demo Only</strong> - For authorized, ethical investigations and educational purposes only.
            This tool does not break Tor's anonymity guarantees.
          </p>
        </footer>
      </div>
    </Router>
  )
}

export default App



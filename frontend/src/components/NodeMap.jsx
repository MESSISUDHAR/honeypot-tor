import React, { useCallback } from 'react'
import ReactFlow, {
  MiniMap,
  Controls,
  Background,
  useNodesState,
  useEdgesState,
  addEdge,
} from 'reactflow'
import 'reactflow/dist/style.css'

function NodeMap({ result }) {
  const [nodes, setNodes, onNodesChange] = useNodesState([])
  const [edges, setEdges, onEdgesChange] = useEdgesState([])

  React.useEffect(() => {
    if (!result) return

    // Create nodes
    const newNodes = []
    const newEdges = []

    // Origin nodes (candidates)
    const topCandidates = (result.candidates || []).slice(0, 3)
    topCandidates.forEach((candidate, index) => {
      newNodes.push({
        id: `origin-${index}`,
        type: 'input',
        data: { label: `Origin\n${candidate.origin_ip}\nConf: ${(candidate.confidence * 100).toFixed(0)}%` },
        position: { x: 50, y: 100 + index * 100 },
        style: {
          background: '#3b82f6',
          color: '#fff',
          border: '2px solid #1e40af',
          borderRadius: '8px',
          padding: '10px',
        },
      })
    })

    // Entry node
    if (result.entry_node) {
      newNodes.push({
        id: 'entry',
        data: { label: `Entry Node\n${result.entry_node.nickname}\n${result.entry_node.ip}` },
        position: { x: 250, y: 200 },
        style: {
          background: '#10b981',
          color: '#fff',
          border: '2px solid #059669',
          borderRadius: '8px',
          padding: '10px',
        },
      })
    }

    // Middle node (optional)
    newNodes.push({
      id: 'middle',
      data: { label: 'Middle Node\n(Relay)' },
      position: { x: 450, y: 200 },
      style: {
        background: '#f59e0b',
        color: '#fff',
        border: '2px solid #d97706',
        borderRadius: '8px',
        padding: '10px',
      },
    })

    // Exit node
    if (result.exit_node) {
      newNodes.push({
        id: 'exit',
        data: { label: `Exit Node\n${result.exit_node.nickname}\n${result.exit_node.ip}` },
        position: { x: 650, y: 200 },
        style: {
          background: '#ef4444',
          color: '#fff',
          border: '2px solid #dc2626',
          borderRadius: '8px',
          padding: '10px',
        },
      })
    }

    // Target (honeypot)
    newNodes.push({
      id: 'target',
      type: 'output',
      data: { label: `Target\n${result.target}` },
      position: { x: 850, y: 200 },
      style: {
        background: '#8b5cf6',
        color: '#fff',
        border: '2px solid #7c3aed',
        borderRadius: '8px',
        padding: '10px',
      },
    })

    // Create edges
    topCandidates.forEach((_, index) => {
      newEdges.push({
        id: `e-origin-${index}-entry`,
        source: `origin-${index}`,
        target: 'entry',
        animated: true,
        style: { stroke: '#3b82f6', strokeWidth: 2 },
      })
    })

    newEdges.push({
      id: 'e-entry-middle',
      source: 'entry',
      target: 'middle',
      animated: true,
      style: { stroke: '#10b981', strokeWidth: 2 },
    })

    newEdges.push({
      id: 'e-middle-exit',
      source: 'middle',
      target: 'exit',
      animated: true,
      style: { stroke: '#f59e0b', strokeWidth: 2 },
    })

    newEdges.push({
      id: 'e-exit-target',
      source: 'exit',
      target: 'target',
      animated: true,
      style: { stroke: '#ef4444', strokeWidth: 2 },
    })

    setNodes(newNodes)
    setEdges(newEdges)
  }, [result, setNodes, setEdges])

  const onConnect = useCallback(
    (params) => setEdges((eds) => addEdge(params, eds)),
    [setEdges]
  )

  return (
    <div style={{ width: '100%', height: '400px' }}>
      <ReactFlow
        nodes={nodes}
        edges={edges}
        onNodesChange={onNodesChange}
        onEdgesChange={onEdgesChange}
        onConnect={onConnect}
        fitView
      >
        <Controls />
        <MiniMap />
        <Background variant="dots" gap={12} size={1} />
      </ReactFlow>
    </div>
  )
}

export default NodeMap


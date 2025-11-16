import React, { useState } from 'react'
import GenerateQuizTab from './tabs/GenerateQuizTab'
import HistoryTab from './tabs/HistoryTab'

function App() {
  const [active, setActive] = useState('generate')

  return (
    <div style={{ padding: '16px', fontFamily: 'Inter, sans-serif' }}>
      <h1>AI Wiki Quiz Generator</h1>
      <div style={{ marginBottom: '12px' }}>
        <button onClick={() => setActive('generate')}>Generate</button>
        <button onClick={() => setActive('history')}>History</button>
      </div>

      {active === 'generate' ? <GenerateQuizTab /> : <HistoryTab />}
    </div>
  )
}

export default App

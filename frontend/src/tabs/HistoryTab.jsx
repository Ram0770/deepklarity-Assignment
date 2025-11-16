import React, { useEffect, useState } from 'react'
import { fetchHistory, fetchQuizById } from '../services/api'
import QuizDisplay from '../components/QuizDisplay'

export default function HistoryTab() {
  const [history, setHistory] = useState([])
  const [loading, setLoading] = useState(true)
  const [selectedQuiz, setSelectedQuiz] = useState(null)

  useEffect(() => {
    async function load() {
      setLoading(true)
      const h = await fetchHistory()
      setHistory(h)
      setLoading(false)
    }
    load()
  }, [])

  async function showDetails(id) {
    const q = await fetchQuizById(id)
    setSelectedQuiz(q)
  }

  return (
    <div>
      <h2>History</h2>
      {loading ? <div>Loading</div> : (
        <table>
          <thead><tr><th>ID</th><th>Title</th><th>URL</th><th>Actions</th></tr></thead>
          <tbody>
            {history.map(item => (
              <tr key={item.id}>
                <td>{item.id}</td>
                <td>{item.title}</td>
                <td><a href={item.url} target="_blank" rel="noreferrer">Link</a></td>
                <td><button onClick={() => showDetails(item.id)}>Details</button></td>
              </tr>
            ))}
          </tbody>
        </table>
      )}

      {selectedQuiz && (
        <div style={{ background: '#fff', padding: '12px', border: '1px solid #111' }}>
          <button onClick={() => setSelectedQuiz(null)}>Close</button>
          <QuizDisplay quiz={selectedQuiz.quiz} />
        </div>
      )}
    </div>
  )
}

import React, { useState } from 'react'
import { postGenerateQuiz } from '../services/api'
import QuizDisplay from '../components/QuizDisplay'

export default function GenerateQuizTab() {
  const [url, setUrl] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)
  const [quiz, setQuiz] = useState(null)

  async function onGenerate(e) {
    e.preventDefault()
    setLoading(true)
    setError(null)
    setQuiz(null)

    try {
      const out = await postGenerateQuiz(url, 6)
      setQuiz(out)
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div>
      <form onSubmit={onGenerate}>
        <input placeholder="Wikipedia URL" value={url} onChange={e => setUrl(e.target.value)} style={{ width: '60%', padding: '8px' }} />
        <button type="submit" disabled={loading}>Generate</button>
      </form>

      {loading && <div>Generating…</div>}
      {error && <div style={{ color: 'red' }}>{error}</div>}

      {quiz && <QuizDisplay quiz={quiz} />}
    </div>
  )
}

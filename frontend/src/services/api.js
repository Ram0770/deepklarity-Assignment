const API_ORIGIN = process.env.REACT_APP_API_ORIGIN || 'http://localhost:8001'

async function postGenerateQuiz(url, num_questions = 6) {
  const resp = await fetch(`${API_ORIGIN}/generate_quiz`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ url, num_questions }),
  })
  if (!resp.ok) throw new Error('Generate request failed: ' + resp.statusText)
  return resp.json()
}

async function fetchHistory() {
  const resp = await fetch(`${API_ORIGIN}/history`)
  if (!resp.ok) throw new Error('Failed to fetch history')
  return resp.json()
}

async function fetchQuizById(id) {
  const resp = await fetch(`${API_ORIGIN}/quiz/${id}`)
  if (!resp.ok) throw new Error('Failed to fetch quiz')
  return resp.json()
}

export { postGenerateQuiz, fetchHistory, fetchQuizById }

import React from 'react'

export default function QuizDisplay({ quiz }) {
  if (!quiz) return null
  return (
    <div>
      <h2>{quiz.title}</h2>
      <p>{quiz.summary}</p>
      <div>
        {quiz.questions.map((q, idx) => (
          <div key={idx} style={{ border: '1px solid #ddd', padding: '8px', margin: '8px 0' }}>
            <h3>{idx + 1}. {q.question}</h3>
            <ul>
              {q.choices.map((c, i) => <li key={i}>{c}</li>)}
            </ul>
            <p><strong>Answer:</strong> {q.choices[q.correct_choice]}</p>
            {q.explanation && <p>{q.explanation}</p>}
          </div>
        ))}
      </div>
    </div>
  )
}

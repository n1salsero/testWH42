/**
 * Главный компонент приложения.
 * initData от Telegram доступен через SDK и передаётся на бэкенд при запросах.
 */
import { useEffect, useState } from 'react'

/** Игрок из API: id, имя, цвет аватара (hex или null). */
interface Player {
  id: number
  name: string
  avatar_color: string | null
}

// В dev без .env используем типичный адрес бэкенда
const API_URL = import.meta.env.VITE_API_URL ?? 'http://localhost:8000'

function App() {
  const [players, setPlayers] = useState<Player[]>([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    let cancelled = false
    async function load() {
      if (!API_URL) {
        setError('Не задан VITE_API_URL')
        setLoading(false)
        return
      }
      try {
        const res = await fetch(`${API_URL}/api/players`)
        if (!res.ok) throw new Error(`Ошибка: ${res.status}`)
        const data = await res.json()
        if (!cancelled) setPlayers(data)
      } catch (e) {
        if (!cancelled) {
          const msg = e instanceof Error ? e.message : 'Ошибка загрузки'
          // Сетевая ошибка (бэкенд не запущен или недоступен)
          setError(
            msg === 'Failed to fetch'
              ? 'Сервер недоступен. Запустите бэкенд (cd backend && poetry run uvicorn app.main:app --reload) и проверьте VITE_API_URL в .env'
              : msg
          )
        }
      } finally {
        if (!cancelled) setLoading(false)
      }
    }
    load()
    return () => { cancelled = true }
  }, [])

  return (
    <div style={{ padding: 16 }}>
      <h1 style={{ fontSize: 24, fontWeight: 600 }}>Telegram Mini App</h1>
      <p style={{ marginBottom: 16 }}>Сеансы настольных игр и бронирование столов.</p>

      <h2 style={{ fontSize: 18, fontWeight: 600, marginBottom: 12 }}>Игроки</h2>
      {loading && <p>Загрузка…</p>}
      {error && <p style={{ color: '#EF4444' }}>{error}</p>}
      {!loading && !error && players.length === 0 && <p>Нет игроков.</p>}
      {!loading && !error && players.length > 0 && (
        <ul style={{ listStyle: 'none', padding: 0, margin: 0 }}>
          {players.map((player) => (
            <li
              key={player.id}
              style={{
                display: 'flex',
                alignItems: 'center',
                gap: 12,
                padding: '8px 0',
                borderBottom: '1px solid #E5E7EB',
              }}
            >
              {/* Аватар: круг с заливкой и две первые буквы имени */}
              <div
                style={{
                  width: 48,
                  height: 48,
                  borderRadius: '50%',
                  backgroundColor: player.avatar_color ?? '#9CA3AF',
                  display: 'flex',
                  alignItems: 'center',
                  justifyContent: 'center',
                  color: '#FFF',
                  fontSize: 16,
                  fontWeight: 600,
                  flexShrink: 0,
                }}
              >
                {player.name.slice(0, 2).toUpperCase()}
              </div>
              <span style={{ fontSize: 16 }}>{player.name}</span>
            </li>
          ))}
        </ul>
      )}
    </div>
  )
}

export default App

import React from 'react'
import ReactDOM from 'react-dom/client'
import { init } from '@telegram-apps/sdk-react'
import App from './App'
import './index.css'

// Инициализация Telegram Web App SDK; вне Telegram просто игнорируем ошибку
try {
  init()
} catch {
  // В браузере (localhost) SDK может не инициализироваться — приложение всё равно показываем
}

const rootEl = document.getElementById('root')
if (!rootEl) throw new Error('Элемент #root не найден в index.html')

ReactDOM.createRoot(rootEl).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>,
)

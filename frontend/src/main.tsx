import React from 'react'
import ReactDOM from 'react-dom/client'
import { init } from '@telegram-apps/sdk-react'
import App from './App'
import './index.css'

// Инициализация Telegram Web App SDK (при открытии вне Telegram — безопасный no-op)
init()

ReactDOM.createRoot(document.getElementById('root')!).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>,
)

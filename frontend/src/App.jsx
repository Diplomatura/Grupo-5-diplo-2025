import React, { useState, useRef, useEffect } from 'react';
import { Send, User, Bot, Menu, LogOut, Trash2 } from 'lucide-react';

// ==========================================
// CONFIGURACIÓN
// ==========================================
const API_BASE_URL = 'http://localhost:8000';

// ==========================================
// COMPONENTES UI
// ==========================================

const Header = ({ onResetSession }) => (
  <header className="w-full bg-white shadow-sm border-b border-gray-100 sticky top-0 z-50">
    <div className="max-w-4xl mx-auto px-4 sm:px-6 h-16 flex items-center justify-between">
      {/* Logo */}
      <div className="flex items-center gap-2">
        <div className="flex flex-col">
          <img
            src="/alveroniDigital.png"
            alt="Alveroni Digital"
            className="h-8 w-auto object-contain"
          />
        </div>
      </div>

      {/* Actions */}
      <div className="flex items-center gap-4">
        <button
          onClick={onResetSession}
          className="flex items-center gap-2 text-sm text-gray-600 hover:text-[#D32F2F] transition-colors"
          title="Reiniciar conversación"
        >
          <Trash2 className="w-4 h-4" />
          <span className="hidden sm:inline">Nueva Sesión</span>
        </button>
      </div>
    </div>
  </header>
);

const ChatMessage = ({ msg }) => {
  const isUser = msg.role === 'user';

  return (
    <div className={`flex w-full ${isUser ? 'justify-end' : 'justify-start'} mb-6 animate-fade-in`}>
      <div className={`flex max-w-[85%] sm:max-w-2xl w-full gap-3 ${isUser ? 'flex-row-reverse' : 'flex-row'}`}>

        {/* Avatar */}
        <div className={`flex-shrink-0 w-20 h-20 rounded-full flex items-center justify-center shadow-sm border border-gray-200 overflow-hidden ${isUser ? 'bg-gray-50' : 'bg-white'}`}>
          {isUser ? (
            <User className="w-5 h-5 text-gray-500" />
          ) : (
            <img
              src="/luisitoIA.png"
              alt="LuisitoIA"
              className="w-full h-full object-cover rounded-full"
            />
          )}
        </div>

        {/* Content */}
        <div className={`flex flex-col ${isUser ? 'items-end' : 'items-start'}`}>
          <div className="mb-1">
            <span className="text-xs font-bold text-gray-500">{isUser ? 'Tú' : 'LuisitoIA'}</span>
          </div>

          <div className={`prose prose-sm max-w-none px-4 py-3 rounded-2xl shadow-sm leading-relaxed ${isUser
            ? 'bg-[#D32F2F] text-white rounded-tr-none'
            : 'bg-white border border-gray-200 text-gray-700 rounded-tl-none'
            }`}>
            {msg.content}
          </div>
        </div>
      </div>
    </div>
  );
};

const ChatInterface = () => {
  const [messages, setMessages] = useState([
    {
      role: 'assistant',
      content: '¡Hola! Soy LuisitoIA. ¿Que libro estás buscando?'
    }
  ]);
  const [input, setInput] = useState('');
  const [isTyping, setIsTyping] = useState(false);

  // Estado para guardar el thread_id que retorna el backend
  const [currentThreadId, setCurrentThreadId] = useState(null);

  const messagesEndRef = useRef(null);
  const scrollToBottom = () => messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });

  useEffect(() => { scrollToBottom(); }, [messages, isTyping]);

  // Función para reiniciar el chat (limpia ID e historial visual)
  const handleReset = () => {
    setMessages([{
      role: 'assistant',
      content: 'Sesión reiniciada. ¿En qué más puedo ayudarte?'
    }]);
    setCurrentThreadId(null);
  };

  const handleSend = async (e) => {
    e.preventDefault();
    if (!input.trim()) return;

    const userMsg = { role: 'user', content: input };
    setMessages(prev => [...prev, userMsg]);
    setInput('');
    setIsTyping(true);

    try {
      // Payload exacto según schemas.py: ChatRequest
      const payload = {
        message: userMsg.content,
        thread_id: currentThreadId // Enviamos null si es la primera vez
      };

      const response = await fetch(`${API_BASE_URL}/v1/chat`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(payload),
      });

      if (!response.ok) {
        throw new Error(`Error HTTP: ${response.status}`);
      }

      // Respuesta exacta según schemas.py: ChatResponse
      const data = await response.json();
      // data = { reply: str, thread_id: str }

      // Guardamos el thread_id para el próximo mensaje
      if (data.thread_id) {
        setCurrentThreadId(data.thread_id);
      }

      const botMsg = {
        role: 'assistant',
        content: data.reply
      };
      setMessages(prev => [...prev, botMsg]);

    } catch (error) {
      console.error("Error en chat:", error);
      const errorMsg = {
        role: 'assistant',
        content: 'Lo siento, hubo un error al conectar con el servidor.'
      };
      setMessages(prev => [...prev, errorMsg]);
    } finally {
      setIsTyping(false);
    }
  };

  return (
    <div className="flex flex-col h-screen bg-gray-50 font-sans text-slate-800">
      <Header onResetSession={handleReset} />

      {/* Background Pattern */}
      <div className="absolute inset-0 bg-[radial-gradient(#e5e7eb_1px,transparent_1px)] [background-size:16px_16px] opacity-40 pointer-events-none z-0"></div>

      {/* Messages Area */}
      <div className="flex-1 overflow-y-auto px-4 py-6 z-10 scroll-smooth">
        <div className="max-w-3xl mx-auto">
          {messages.map((msg, idx) => (
            <ChatMessage key={idx} msg={msg} />
          ))}

          {isTyping && (
            <div className="flex w-full justify-start mb-6 animate-pulse">
              <div className="flex items-center gap-3">
                <div className="w-8 h-8 rounded-full bg-red-50 border border-red-100 flex items-center justify-center">
                  <Bot className="w-5 h-5 text-[#D32F2F]" />
                </div>
                <div className="bg-white border border-gray-200 px-4 py-3 rounded-2xl rounded-tl-none shadow-sm flex items-center gap-1">
                  <div className="w-1.5 h-1.5 bg-gray-400 rounded-full animate-bounce"></div>
                  <div className="w-1.5 h-1.5 bg-gray-400 rounded-full animate-bounce delay-100"></div>
                  <div className="w-1.5 h-1.5 bg-gray-400 rounded-full animate-bounce delay-200"></div>
                </div>
              </div>
            </div>
          )}
          <div ref={messagesEndRef} />
        </div>
      </div>

      {/* Input Area */}
      <div className="bg-white border-t border-gray-200 p-4 sticky bottom-0 z-20">
        <div className="max-w-3xl mx-auto relative">
          <form onSubmit={handleSend} className="relative shadow-lg rounded-2xl border border-gray-200 bg-white focus-within:ring-2 focus-within:ring-[#D32F2F]/20 focus-within:border-[#D32F2F] transition-all">
            <input
              type="text"
              value={input}
              onChange={(e) => setInput(e.target.value)}
              placeholder="Escribe tu mensaje aquí..."
              className="w-full py-3.5 pl-5 pr-14 text-gray-700 bg-transparent rounded-2xl focus:outline-none placeholder-gray-400 text-sm sm:text-base"
              autoFocus
            />
            <button
              type="submit"
              disabled={!input.trim() || isTyping}
              className={`absolute right-2 top-1/2 transform -translate-y-1/2 p-2 rounded-xl transition-all ${input.trim()
                ? 'bg-[#D32F2F] text-white hover:bg-[#b71c1c] shadow-md'
                : 'bg-gray-100 text-gray-300'
                }`}
            >
              <Send size={18} />
            </button>
          </form>
          <div className="text-center mt-2">
            <p className="text-[10px] text-gray-400">
              ID de Sesión: {currentThreadId || 'Esperando...'}
            </p>
          </div>
        </div>
      </div>

      <style jsx global>{`
                @keyframes fadeIn {
                    from { opacity: 0; transform: translateY(5px); }
                    to { opacity: 1; transform: translateY(0); }
                }
                .animate-fade-in {
                    animation: fadeIn 0.3s ease-out forwards;
                }
            `}</style>
    </div>
  );
};

export default ChatInterface;
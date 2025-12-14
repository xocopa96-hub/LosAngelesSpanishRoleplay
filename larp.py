import React, { useState, useEffect } from 'react';
import { Users, Gamepad2, Shield, Trophy, TrendingUp, MessageCircle } from 'lucide-react';

export default function LASpanishRP() {
  const [activeSection, setActiveSection] = useState('home');
  const [scrollY, setScrollY] = useState(0);

  useEffect(() => {
    const handleScroll = () => setScrollY(window.scrollY);
    window.addEventListener('scroll', handleScroll);
    return () => window.removeEventListener('scroll', handleScroll);
  }, []);

  const stats = [
    { icon: Users, value: '2,500+', label: 'Jugadores Activos' },
    { icon: Shield, value: '20+', label: 'Staff Activo' },
    { icon: Trophy, value: '3+', label: 'Facciones' },
    { icon: TrendingUp, value: '99.9%', label: 'Uptime' }
  ];

  const features = [
    {
      icon: Gamepad2,
      title: 'Roleplay Realista',
      desc: 'Experimenta la vida en Los Angeles con sistemas avanzados de economía, trabajos y propiedades.'
    },
    {
      icon: Shield,
      title: 'Staff Profesional',
      desc: 'Equipo dedicado 24/7 para garantizar la mejor experiencia de juego sin interrupciones.'
    },
    {
      icon: MessageCircle,
      title: 'Comunidad Activa',
      desc: 'Únete a miles de jugadores hispanohablantes apasionados por el roleplay de calidad.'
    }
  ];

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-900 via-purple-900 to-gray-900 text-white">
      {/* Header con efecto parallax */}
      <header 
        className="fixed top-0 w-full z-50 transition-all duration-300"
        style={{
          background: scrollY > 50 ? 'rgba(17, 24, 39, 0.95)' : 'transparent',
          backdropFilter: scrollY > 50 ? 'blur(10px)' : 'none'
        }}
      >
        <nav className="container mx-auto px-6 py-4 flex justify-between items-center">
          <div className="flex items-center space-x-3">
            <div className="w-12 h-12 bg-gradient-to-br from-purple-500 to-pink-500 rounded-lg flex items-center justify-center font-bold text-xl">
              LA
            </div>
            <div>
              <h1 className="text-xl font-bold">Los Angeles Spanish RP</h1>
              <p className="text-xs text-purple-300">ER:LC Server</p>
            </div>
          </div>
          <div className="hidden md:flex space-x-8">
            {['Inicio', 'Características', 'Reglas', 'Discord'].map((item) => (
              <button
                key={item}
                className="text-sm font-medium hover:text-purple-400 transition-colors"
                onClick={() => setActiveSection(item.toLowerCase())}
              >
                {item}
              </button>
            ))}
          </div>
        </nav>
      </header>

      {/* Hero Section con animación */}
      <section className="relative pt-32 pb-20 px-6 overflow-hidden">
        <div className="absolute inset-0 opacity-20">
          <div className="absolute top-1/4 left-1/4 w-96 h-96 bg-purple-500 rounded-full filter blur-3xl animate-pulse"></div>
          <div className="absolute bottom-1/4 right-1/4 w-96 h-96 bg-pink-500 rounded-full filter blur-3xl animate-pulse" style={{ animationDelay: '1s' }}></div>
        </div>
        
        <div className="container mx-auto text-center relative z-10">
          <div className="inline-block mb-4 px-4 py-2 bg-purple-500/20 border border-purple-500/50 rounded-full text-sm backdrop-blur-sm">
            🎮 Servidor ER:LC Premium
          </div>
          <h2 className="text-6xl md:text-7xl font-bold mb-6 bg-gradient-to-r from-purple-400 via-pink-500 to-purple-400 bg-clip-text text-transparent animate-gradient">
            Los Angeles Spanish RP
          </h2>
          <p className="text-xl md:text-2xl text-gray-300 mb-8 max-w-2xl mx-auto">
            Vive la experiencia de roleplay más inmersiva en español. Únete a nuestra comunidad y crea tu historia en LA.
          </p>
          <div className="flex flex-col sm:flex-row gap-4 justify-center">
            <a 
              href="https://discord.gg/S9X9R5um" 
              target="_blank" 
              rel="noopener noreferrer"
              className="px-8 py-4 bg-gradient-to-r from-purple-600 to-pink-600 rounded-lg font-bold text-lg hover:scale-105 transform transition-all shadow-lg shadow-purple-500/50 hover:shadow-purple-500/70"
            >
              Unirse Ahora
            </a>
            <a 
              href="https://docs.google.com/document/d/1F4-QkllYYS-88ysfILjuQoG07UpK3DXM7bf55rr0MKA/edit?tab=t.0#heading=h.90gb8en5iqaj" 
              target="_blank" 
              rel="noopener noreferrer"
              className="px-8 py-4 bg-white/10 backdrop-blur-sm rounded-lg font-bold text-lg hover:bg-white/20 transition-all border border-white/20"
            >
              Ver Reglas
            </a>
          </div>
        </div>

        {/* Stats animados */}
        <div className="container mx-auto mt-20 grid grid-cols-2 md:grid-cols-4 gap-6 relative z-10">
          {stats.map((stat, idx) => (
            <div
              key={idx}
              className="bg-white/5 backdrop-blur-md border border-white/10 rounded-xl p-6 hover:bg-white/10 transition-all transform hover:scale-105"
              style={{ animationDelay: `${idx * 0.1}s` }}
            >
              <stat.icon className="w-8 h-8 text-purple-400 mb-3 mx-auto" />
              <div className="text-3xl font-bold mb-1">{stat.value}</div>
              <div className="text-sm text-gray-400">{stat.label}</div>
            </div>
          ))}
        </div>
      </section>

      {/* Features Section */}
      <section className="py-20 px-6 bg-black/20">
        <div className="container mx-auto">
          <h3 className="text-4xl font-bold text-center mb-16">
            ¿Por qué elegirnos?
          </h3>
          <div className="grid md:grid-cols-3 gap-8">
            {features.map((feature, idx) => (
              <div
                key={idx}
                className="group bg-gradient-to-br from-purple-900/50 to-pink-900/50 border border-purple-500/30 rounded-2xl p-8 hover:border-purple-500 transition-all transform hover:-translate-y-2 hover:shadow-2xl hover:shadow-purple-500/30"
              >
                <div className="w-16 h-16 bg-gradient-to-br from-purple-500 to-pink-500 rounded-xl flex items-center justify-center mb-6 group-hover:scale-110 transition-transform">
                  <feature.icon className="w-8 h-8" />
                </div>
                <h4 className="text-2xl font-bold mb-4">{feature.title}</h4>
                <p className="text-gray-300 leading-relaxed">{feature.desc}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Facciones Preview */}
      <section className="py-20 px-6">
        <div className="container mx-auto">
          <h3 className="text-4xl font-bold text-center mb-16">
            Facciones Disponibles
          </h3>
          <div className="grid md:grid-cols-3 gap-6">
            {[
              { name: 'LSPD', color: 'from-blue-600 to-blue-800', emoji: '👮' },
              { name: 'EMS', color: 'from-red-600 to-red-800', emoji: '🚑' },
              { name: 'DOJ', color: 'from-yellow-600 to-yellow-800', emoji: '⚖️' },
              { name: 'Mafia', color: 'from-gray-700 to-gray-900', emoji: '🕴️' },
              { name: 'Mecánicos', color: 'from-orange-600 to-orange-800', emoji: '🔧' },
              { name: 'Civiles', color: 'from-green-600 to-green-800', emoji: '👔' }
            ].map((faction, idx) => (
              <div
                key={idx}
                className={`bg-gradient-to-br ${faction.color} rounded-xl p-6 text-center hover:scale-105 transform transition-all cursor-pointer border border-white/10 hover:border-white/30`}
              >
                <div className="text-5xl mb-3">{faction.emoji}</div>
                <h4 className="text-xl font-bold">{faction.name}</h4>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* CTA Final */}
      <section className="py-20 px-6 bg-gradient-to-r from-purple-900/50 to-pink-900/50">
        <div className="container mx-auto text-center">
          <h3 className="text-5xl font-bold mb-6">¿Listo para comenzar tu historia?</h3>
          <p className="text-xl text-gray-300 mb-8 max-w-2xl mx-auto">
            Únete a miles de jugadores y vive la mejor experiencia de roleplay en español
          </p>
          <a 
            href="https://discord.gg/S9X9R5um" 
            target="_blank" 
            rel="noopener noreferrer"
            className="inline-block px-12 py-5 bg-gradient-to-r from-purple-600 to-pink-600 rounded-xl font-bold text-xl hover:scale-105 transform transition-all shadow-2xl shadow-purple-500/50 hover:shadow-purple-500/70"
          >
            Conectar al Servidor
          </a>
        </div>
      </section>

      {/* Footer */}
      <footer className="py-10 px-6 bg-black/40 border-t border-white/10">
        <div className="container mx-auto text-center text-gray-400">
          <p className="mb-2">© 2024 Los Angeles Spanish RP | ER:LC</p>
          <p className="text-sm mb-3">Todos los derechos reservados a Esteban</p>
          <div className="flex justify-center items-center gap-2">
            <a 
              href="https://www.tiktok.com/@r1cht3r_rp" 
              target="_blank" 
              rel="noopener noreferrer"
              className="flex items-center gap-2 text-gray-400 hover:text-white transition-colors"
            >
              <svg 
                className="w-5 h-5" 
                viewBox="0 0 24 24" 
                fill="currentColor"
              >
                <path d="M19.59 6.69a4.83 4.83 0 0 1-3.77-4.25V2h-3.45v13.67a2.89 2.89 0 0 1-5.2 1.74 2.89 2.89 0 0 1 2.31-4.64 2.93 2.93 0 0 1 .88.13V9.4a6.84 6.84 0 0 0-1-.05A6.33 6.33 0 0 0 5 20.1a6.34 6.34 0 0 0 10.86-4.43v-7a8.16 8.16 0 0 0 4.77 1.52v-3.4a4.85 4.85 0 0 1-1-.1z"/>
              </svg>
              <span className="text-sm">@r1cht3r_rp</span>
            </a>
          </div>
        </div>
      </footer>

      <style jsx>{`
        @keyframes gradient {
          0%, 100% { background-position: 0% 50%; }
          50% { background-position: 100% 50%; }
        }
        .animate-gradient {
          background-size: 200% 200%;
          animation: gradient 3s ease infinite;
        }
      `}</style>
    </div>
  );
}
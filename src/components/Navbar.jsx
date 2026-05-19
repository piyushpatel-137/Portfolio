import { BriefcaseBusiness, GraduationCap, Home, Mail, Sparkles } from 'lucide-react';
import { useEffect, useState } from 'react';
import { navItems } from '../data/portfolio.js';

const icons = {
  home: Home,
  education: GraduationCap,
  skills: Sparkles,
  projects: BriefcaseBusiness,
  contact: Mail,
};

export default function Navbar() {
  const [activeSection, setActiveSection] = useState('home');

  useEffect(() => {
    const sections = navItems
      .map((item) => document.getElementById(item.id))
      .filter(Boolean);

    const observer = new IntersectionObserver(
      (entries) => {
        const visible = entries
          .filter((entry) => entry.isIntersecting)
          .sort((a, b) => b.intersectionRatio - a.intersectionRatio)[0];

        if (visible?.target?.id) {
          setActiveSection(visible.target.id);
        }
      },
      { rootMargin: '-35% 0px -55% 0px', threshold: [0.1, 0.25, 0.5] },
    );

    sections.forEach((section) => observer.observe(section));

    return () => observer.disconnect();
  }, []);

  return (
    <header className="fixed left-1/2 top-4 z-50 w-[min(92vw,560px)] -translate-x-1/2">
      <nav className="flex items-center justify-between gap-1 rounded-full border border-white/10 bg-zinc-950/80 p-2 shadow-panel backdrop-blur-xl">
        {navItems.map((item) => {
          const Icon = icons[item.icon];
          const isActive = activeSection === item.id;

          return (
            <a
              key={item.id}
              href={`#${item.id}`}
              aria-label={item.label}
              title={item.label}
              className={`group flex h-11 min-w-11 items-center justify-center gap-2 rounded-full px-3 text-sm font-medium transition ${
                isActive
                  ? 'bg-teal-300 text-zinc-950 shadow-glow'
                  : 'text-slate-300 hover:bg-white/10 hover:text-white'
              }`}
            >
              <Icon size={19} aria-hidden="true" />
              <span className="hidden sm:inline">{item.label}</span>
            </a>
          );
        })}
      </nav>
    </header>
  );
}

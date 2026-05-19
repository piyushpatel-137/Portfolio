import { CheckCircle2 } from 'lucide-react';
import { skills } from '../data/portfolio.js';
import Reveal from './Reveal.jsx';

export default function SkillsGrid() {
  return (
    <div className="grid gap-5 md:grid-cols-2">
      {skills.map((group, index) => (
        <Reveal key={group.title} delay={index * 90}>
          <article className="h-full rounded-3xl border border-white/10 bg-white/[0.055] p-6 shadow-panel">
            <h3 className="text-xl font-semibold text-white">{group.title}</h3>
            <div className="mt-5 flex flex-wrap gap-3">
              {group.items.map((skill) => (
                <span
                  key={skill}
                  className="inline-flex items-center gap-2 rounded-full border border-white/10 bg-zinc-950/70 px-4 py-2 text-sm text-slate-200"
                >
                  <CheckCircle2 size={16} className="text-teal-300" aria-hidden="true" />
                  {skill}
                </span>
              ))}
            </div>
          </article>
        </Reveal>
      ))}
    </div>
  );
}

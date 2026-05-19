import { stats } from '../data/portfolio.js';
import Reveal from './Reveal.jsx';

export default function Stats() {
  return (
    <div className="grid gap-3 sm:grid-cols-3">
      {stats.map((stat, index) => (
        <Reveal key={stat.label} delay={index * 80}>
          <div className="rounded-3xl border border-white/10 bg-white/[0.055] p-5">
            <p className="text-3xl font-bold text-white">{stat.value}</p>
            <p className="mt-2 text-sm leading-6 text-slate-400">{stat.label}</p>
          </div>
        </Reveal>
      ))}
    </div>
  );
}

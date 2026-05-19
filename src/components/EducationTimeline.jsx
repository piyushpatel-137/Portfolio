import { CalendarDays } from 'lucide-react';
import { education } from '../data/portfolio.js';
import Reveal from './Reveal.jsx';

export default function EducationTimeline() {
  return (
    <div className="relative space-y-6 before:absolute before:left-4 before:top-2 before:h-[calc(100%-1rem)] before:w-px before:bg-white/10 md:before:left-1/2">
      {education.map((item, index) => (
        <Reveal key={item.degree} delay={index * 120}>
          <article
            className={`relative grid gap-4 md:grid-cols-2 ${
              index % 2 === 0 ? '' : 'md:[&>div]:col-start-2'
            }`}
          >
            <span className="absolute left-4 top-7 z-10 h-3 w-3 -translate-x-1/2 rounded-full bg-amber-300 ring-8 ring-amber-300/10 md:left-1/2" />
            <div className="ml-10 rounded-3xl border border-white/10 bg-white/[0.055] p-6 shadow-panel md:ml-0">
              <div className="mb-4 flex flex-wrap items-center gap-3 text-sm text-slate-400">
                <span className="inline-flex items-center gap-2 rounded-full border border-white/10 bg-zinc-950/70 px-3 py-1">
                  <CalendarDays size={15} aria-hidden="true" />
                  {item.period}
                </span>
              </div>
              <h3 className="text-xl font-semibold text-white">{item.degree}</h3>
              <p className="mt-2 font-medium text-teal-200">{item.school}</p>
              <p className="mt-4 leading-7 text-slate-300">{item.detail}</p>
            </div>
          </article>
        </Reveal>
      ))}
    </div>
  );
}

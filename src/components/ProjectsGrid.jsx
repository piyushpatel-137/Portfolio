import { ExternalLink, Github } from 'lucide-react';
import { projects } from '../data/portfolio.js';
import Reveal from './Reveal.jsx';

export default function ProjectsGrid() {
  return (
    <div className="grid gap-5 lg:grid-cols-3">
      {projects.map((project, index) => (
        <Reveal key={project.title} delay={index * 120}>
          <article className="group flex h-full flex-col rounded-3xl border border-white/10 bg-white/[0.055] p-6 shadow-panel transition hover:-translate-y-1 hover:border-teal-300/40">
            <p className="text-sm font-semibold uppercase tracking-[0.18em] text-rose-200">
              {project.type}
            </p>
            <h3 className="mt-4 text-2xl font-bold text-white">{project.title}</h3>
            <p className="mt-4 flex-1 leading-7 text-slate-300">{project.description}</p>

            <div className="mt-6 flex flex-wrap gap-2">
              {project.tags.map((tag) => (
                <span
                  key={tag}
                  className="rounded-full border border-white/10 bg-zinc-950/70 px-3 py-1 text-xs font-medium text-slate-300"
                >
                  {tag}
                </span>
              ))}
            </div>

            <div className="mt-6 flex gap-3">
              {project.links.map((link) => {
                const Icon = link.label === 'Code' ? Github : ExternalLink;

                return (
                  <a
                    key={link.label}
                    href={link.url}
                    aria-label={`${project.title} ${link.label}`}
                    title={`${project.title} ${link.label}`}
                    className="inline-flex h-11 w-11 items-center justify-center rounded-full border border-white/10 bg-zinc-950/70 text-slate-200 transition hover:bg-teal-300 hover:text-zinc-950"
                  >
                    <Icon size={18} aria-hidden="true" />
                  </a>
                );
              })}
            </div>
          </article>
        </Reveal>
      ))}
    </div>
  );
}

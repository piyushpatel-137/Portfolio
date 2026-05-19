import Reveal from './Reveal.jsx';

export default function Section({ id, eyebrow, title, description, children, className = '' }) {
  return (
    <section id={id} className={`scroll-mt-24 px-5 py-24 sm:px-8 lg:px-12 ${className}`}>
      <div className="mx-auto w-full max-w-6xl">
        <Reveal>
          <div className="mb-12 max-w-3xl">
            <p className="mb-3 text-sm font-semibold uppercase tracking-[0.2em] text-teal-300">
              {eyebrow}
            </p>
            <h2 className="text-3xl font-bold text-white sm:text-4xl">{title}</h2>
            {description ? (
              <p className="mt-4 text-base leading-8 text-slate-300">{description}</p>
            ) : null}
          </div>
        </Reveal>

        {children}
      </div>
    </section>
  );
}

const tenses = [
  {
    title: "Present simple",
    use: "Habits and facts",
    form: "Base verb · add -s or -es for he, she or it",
    example: <>She <strong>walks</strong> to school every day.</>,
  },
  {
    title: "Past simple",
    use: "Finished actions at a specific time",
    form: "Past form of the verb",
    example: <>She <strong>walked</strong> to school yesterday.</>,
  },
  {
    title: "Present perfect",
    use: "Experiences up to now",
    form: "Have or has + past participle",
    example: <>She <strong>has walked</strong> this route many times.</>,
  },
  {
    title: "Future simple",
    use: "Predictions and decisions",
    form: "Will + base verb",
    example: <>I think she <strong>will walk</strong> to school tomorrow.</>,
  },
];

export function CoreTenses() {
  return (
    <section lang="en" className="shrink-0 space-y-4 rounded-xl bg-blue-50 p-4 sm:p-6">
      <h2 className="text-xl font-bold text-wewin-navy">Four core tenses</h2>
      <div className="grid gap-3 md:grid-cols-2">
        {tenses.map(({ title, use, form, example }) => (
          <article key={title} className="space-y-2 rounded-lg border-l-4 border-blue-600 bg-white p-4">
            <h3 className="font-bold text-wewin-navy">{title}</h3>
            <p className="text-sm text-zinc-600">{use}</p>
            <p className="text-sm font-medium text-blue-800">{form}</p>
            <p>{example}</p>
          </article>
        ))}
      </div>
      <h3 className="font-bold text-wewin-navy">Present simple with <em>be</em></h3>
      <div className="grid gap-3 lg:grid-cols-3">
        {[
          ["I", "am", "I am ready."],
          ["He, she, it", "is", "She is not late."],
          ["You, we, they", "are", "Are your classmates ready?"],
        ].map(([subject, verb, example]) => (
          <div key={verb} className="rounded-lg bg-white p-4">
            <p className="font-semibold">{subject} <strong className="text-blue-700">{verb}</strong></p>
            <p className="mt-2">{example}</p>
          </div>
        ))}
      </div>
    </section>
  );
}

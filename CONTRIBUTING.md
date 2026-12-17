# Contributing

Contributions that help: new AI-tell patterns with real
examples (Indonesian especially), platform shape updates,
before/after examples with facts preserved, and bug reports
where a rewrite changed meaning.

Rules:

- Original wording only. Distil principles; never paste text
  from other skills, posts, or articles without permission.
- Examples must keep facts, numbers, and claims identical
  between before and after.
- No detector claims. The audit counts patterns; it does not
  prove authorship.
- Run `bash tests/run.sh` before opening a pull request; the
  validator, eval, and deliberate-failure tests must pass.
- New triggers must not collide with sibling packs (efisiensi,
  coding, video, bug hunter); eval checks this.

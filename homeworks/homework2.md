# Homework 2 — Clean Code & Containerisation

**Topics:** Clean code · Docker
**Format:** Individual · your own branch
**Total:** 10 points  (+2 extra)

---

The project script was written badly on purpose. This is the homework where you fix it, and then package it so it runs anywhere.

Work solo on a real-name branch off `develop`, and rebase before you're done. I judge every submission myself; engineering hygiene is assumed, not rewarded.

Tick the boxes for what you completed — this is how you tell me what you attempted.

---

## Task 1 — Refactor into a real project (7 points)

Turn the cursed script into code you'd be willing to put your name on. Behaviour stays the same — you're changing how it reads, not what it does. How you structure it is your call, and different good answers exist; be ready to defend your decisions.

- [ ] Names and readability throughout the code *(1)*
- [ ] Every smell in the original found and removed *(2)*
- [ ] Clear module structure with separated responsibilities *(2)*
- [ ] A single entry point that runs the whole pipeline *(2)*

---

## Task 2 — Containerise the project (3 points)

Package the project into an image that runs with nothing installed on the host. Running the container should do real work on its own — execute your entry point and report the metrics.

- [ ] A working `Dockerfile` that builds the project *(1)*
- [ ] A `.dockerignore` that keeps the build clean *(1)*
- [ ] An image that runs the entry point and reports metrics on start *(1)*

---

## Extra credit — Volumes (+2 points)

A container's filesystem disappears when it exits. Make the container's results survive on your machine instead. We didn't cover this in the lecture — that's the point.

- [ ] The container's results persist on the host after it exits *(+1)*
- [ ] A written explanation of your approach and why it's needed *(+1)*

---

## Before you submit

- [ ] Work is on a real-name branch off `develop`
- [ ] Branch is rebased onto the latest `develop`
- [ ] No secrets committed — the pipeline hard-fails on this
- [ ] Branch is pushed; not merged

---

## Points

| | |
|---|---|
| Refactor | 6 |
| Docker | 4 |
| Volumes (extra) | +2 |
| **Total** | **10 (+2)** |

---

I grade on overall quality within each line above. A rename-one-variable "refactor" or a container that only builds won't go far. I'm looking for clear thinking, honest structure, and choices you can stand behind.
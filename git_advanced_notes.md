## Understanding Git Branching History

### Step 1. Start with `main`

```text
A ─── B ─── C  (main)
```

### Step 2. Create a new branch

```bash
git switch -c experiment
```

Both branches point to commit C.

### Step 3. Make changes and commit on `experiment`

```bash
git add .
git commit -m "Add MLflow experiment"
```

Now:

```text
A ─── B ─── C ─── D  (experiment)
            ↑
           main
```

At this point, there is technically a new branch, but the histories haven't diverged. The `experiment` branch simply contains one additional commit on top of `main`.

### Step 4. Switch back to `main` and make a different commit

```bash
git switch main

# Make different changes

git add .
git commit -m "Update main"
```

Now:

```text
              D  (experiment)
             /
A ─── B ─── C
             \
              E  (main)
```

Now we have a **true branching history**:

- `experiment` contains commit D, which doesn't exist in `main`.
- `main` contains commit E, which doesn't exist in `experiment`.
- Both branches share C as their common ancestor.

### Key Concept

A true branching history occurs when two branches have different commits after their last common ancestor.

In other words, the histories have diverged because each branch has evolved independently.




.BEFORE PUSHING THINGS IN A LOCAL BRANCH TO THE REMOTE BRANCH, THE LOCAL BRANCH SHOULD HAVE A REMOTE BRANCH ASSOCIATED FIRST ! 

---> git branch -u origin/new branch
Rmq: upstream = Remote ---> Upstream tracking = Remote tracking 
# Running with Docker

Build the image:

    docker build -t taxiflow .

Run it (trains the model and prints the metrics):

    docker run --rm taxiflow

## Keeping the results

The pipeline writes `results.csv`, `metrics.json` and `fares.png` into
`/app/output` inside the container. A container gets a fresh, temporary
filesystem every time it runs, and that filesystem is thrown away when the
container exits, so those files disappear with it.

To keep them, mount a folder from your machine onto `/app/output`:

    docker run --rm -v "$(pwd)/output:/app/output" taxiflow

With the mount, the container writes straight into your local `./output`
folder instead of its own temporary filesystem, so the files are still there
after it exits. This is needed because the results are the point of the run,
and without a mount every run would lose them.

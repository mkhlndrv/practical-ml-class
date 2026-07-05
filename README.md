# taxiflow

predicts high tip trips for swifthail.

## Git flow workflow

### one-time: get the repo
```
git clone https://github.com/vasiliev-nick/practical-ml-class.git
cd practical-ml-class
```

### always start a feature FROM develop, never main
```
git checkout develop
git pull origin develop
git checkout -b feature/<yourname>-<short-description>
```
e.g.  feature/alice-isolation-forest

### ... do the work, then ...
```
git add .
git commit -m "Add isolation-forest anomaly detector"
git push -u origin feature/alice-isolation-forest
```

### how to run

```
pip install -r requirements.txt
python -m taxiflow
```

trains the model and prints the metrics. results are written to `output/`.

to run it in docker instead, see [docs/DOCKER.md](docs/DOCKER.md).

## files

- taxiflow/ - the pipeline (run with `python -m taxiflow`)
- metrics.py - precision/recall/f1
- config.txt - model, threshold, split
- data.csv - the data
- make_sample_data.py - regenerates data.csv

## notes

change `model` in config.txt to use a different model (rf/logreg/tree)

# SpaceX Falcon 9 first-stage landing prediction
IBM Applied Data Science Capstone — learning implementation.

## Data
Historical 90-row course dataset, 2010–2020. The processed CSV is mirrored from https://github.com/Abhigyan-RA/SpaceX-capstone/blob/HEAD/dataset_part_2.csv . Original course source: IBM Skills Network DS0321EN. No claim is made that the learner personally collected this snapshot. Live API and Wikipedia collection are separate examples and may return a different time window.

## Run locally
```
python -m pip install -r requirements.txt
python analysis.py
python dashboard.py
```
Open the Dash URL printed in the terminal. To attempt fresh collection, run `python collect.py`.

The analysis uses the processed historical dataset, encodes categorical predictors within a training pipeline, and tunes four classifiers via five-fold cross-validation on the training partition. Test results are written to outputs/models.csv. The test set is not used for model selection. Outputs include charts, SQL result tables and a Folium HTML map.

## Limitations
Historical sample is small; unsuccessful class includes missions without attempted recovery. Models are educational, not operational. The API collector is not a recreation of the complete original IBM enrichment pipeline. Proximity analysis and original IBM presentation template are not included. Code requires local execution and review before reporting results.

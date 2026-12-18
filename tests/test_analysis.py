"""Regression tests use the original workbook and never overwrite the tracked CSV."""
import contextlib
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest

import matplotlib
import pandas as pd

matplotlib.use("Agg")

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "python"))
from benchmark import dependency_groups, folds
from validation import read_clean, validate


class AnalysisTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.df = read_clean().sort_values("customer_id").reset_index(drop=True)

    def test_workbook_round_trip(self):
        path = ROOT / "notebooks/data_cleaning_and_analysis.ipynb"
        cells = json.loads(path.read_text(encoding="utf8"))["cells"]
        scope = {}
        with tempfile.TemporaryDirectory() as temp, contextlib.redirect_stdout(io.StringIO()):
            output = Path(temp) / "result.csv"
            for i, cell in enumerate(cells):
                if cell["cell_type"] == "code":
                    exec(compile("".join(cell["source"]), f"cell-{i}", "exec"), scope)
                    scope["CLEANED_DATA_PATH"] = output
            pd.testing.assert_frame_equal(read_clean(output), self.df)
            scope["plt"].close("all")

    def test_population(self):
        df = self.df
        self.assertEqual(df.shape, (5630, 33))
        self.assertEqual(df.churn.sum(), 948)
        self.assertEqual(df.data_quality_flag.sum(), 12)
        for subset, expected in [
            (df[df.retention_segment != "4. Other"], (2571, 769)),
            (df[df.tenure_months.isna() & df.complaint_flag.eq(1)], (71, 47)),
            (df[df.order_count.ge(6) & df.complaint_flag.eq(1)], (223, 74)),
        ]:
            self.assertEqual((len(subset), subset.churn.sum()), expected)

    def test_contract(self):
        for bad in [self.df.iloc[:0], self.df.iloc[[0, 0]], self.df.drop(columns="churn"),
                    self.df.assign(order_count=-1), self.df.assign(retention_segment="4. Other")]:
            with self.assertRaises(ValueError):
                validate(bad)

    def test_split_isolation(self):
        groups = dependency_groups(self.df)
        self.assertTrue((groups[:2815] == groups[2815:]).all())
        profiles = pd.util.hash_pandas_object(self.df.iloc[:, 2:20], index=False).to_numpy()
        for train, test in folds(self.df):
            for values in (groups, profiles):
                self.assertTrue(set(values[train]).isdisjoint(values[test]))

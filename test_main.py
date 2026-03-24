import unittest
import pandas as pd
import os
import sys
from medical_data_visualizer import df, draw_cat_plot, draw_heat_map


class TestMedicalDataVisualizer(unittest.TestCase):
    
    def setUp(self):
        """Set up test fixtures"""
        self.df = df.copy()
    
    def test_overweight_column(self):
        """Test that overweight column was created correctly"""
        self.assertIn('overweight', self.df.columns)
        self.assertEqual(self.df['overweight'].dtype, int)
    
    def test_cholesterol_normalization(self):
        """Test that cholesterol values are normalized to 0 and 1"""
        self.assertTrue(all(self.df['cholesterol'].isin([0, 1])))
    
    def test_gluc_normalization(self):
        """Test that glucose values are normalized to 0 and 1"""
        self.assertTrue(all(self.df['gluc'].isin([0, 1])))
    
    def test_draw_cat_plot_creates_file(self):
        """Test that catplot.png is created"""
        if os.path.exists('catplot.png'):
            os.remove('catplot.png')
        
        fig = draw_cat_plot()
        self.assertTrue(os.path.exists('catplot.png'))
        self.assertIsNotNone(fig)
        
        # Clean up
        if os.path.exists('catplot.png'):
            os.remove('catplot.png')
    
    def test_draw_heat_map_creates_file(self):
        """Test that heatmap.png is created"""
        if os.path.exists('heatmap.png'):
            os.remove('heatmap.png')
        
        fig = draw_heat_map()
        self.assertTrue(os.path.exists('heatmap.png'))
        self.assertIsNotNone(fig)
        
        # Clean up
        if os.path.exists('heatmap.png'):
            os.remove('heatmap.png')
    
    def test_data_loaded(self):
        """Test that data was loaded successfully"""
        self.assertIsNotNone(self.df)
        self.assertGreater(len(self.df), 0)
    
    def test_required_columns(self):
        """Test that all required columns exist"""
        required_columns = ['age', 'sex', 'ap_hi', 'ap_lo', 'cholesterol', 
                           'gluc', 'smoke', 'alco', 'active', 'cardio', 'overweight']
        for col in required_columns:
            self.assertIn(col, self.df.columns)


if __name__ == '__main__':
    unittest.main()

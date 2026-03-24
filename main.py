# This is the main entry point for the project
# It can be used for development and testing purposes

from medical_data_visualizer import draw_cat_plot, draw_heat_map


def main():
    """Main entry point for the Medical Data Visualizer"""
    # Generate categorical plot showing counts of good and bad outcomes
    print("Generating categorical plot...")
    draw_cat_plot()
    print("Categorical plot saved to catplot.png")
    
    # Generate heat map showing correlations
    print("Generating heat map...")
    draw_heat_map()
    print("Heat map saved to heatmap.png")
    
    print("\nProject complete! Both visualizations have been generated.")


if __name__ == '__main__':
    main()

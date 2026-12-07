# penguin_stats.py
# Carea Baker
# 11/17/2026
# Functions for calculating and classifying penguin statistics

def calculate_percentage(count, total):
    """Calculates and returns the percentage of a count relative to the total."""
    # Divide the species count by the total and convert tot a percentage
    return count / total * 100

def classify_species(percent):
    """Classifies a species group size based on its percentage."""
    # Group species into small, medium, or large based on percentage thresholds
    if percent < 25:
        return "small"
    elif percent < 40:
        return "medium"
    else:
        return "large"

def get_position_description(selected_species, largest_species, smallest_species):
    """Determines whether a species is the largest, smallest, or middle-sized."""
    # Compare the selected species against the dataset extremes
    if selected_species == largest_species:
        return "largest"
    elif selected_species == smallest_species:
        return "smallest"
    else:
        return "middle-sized"

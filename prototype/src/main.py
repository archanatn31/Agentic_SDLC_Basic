#!/usr/bin/env python3
"""
Main entry point for the requirements analysis and task decomposition prototype.
"""

import argparse
import json
import sys
from pathlib import Path

from requirements_processor import RequirementsProcessor
from task_decomposer import TaskDecomposer
from output_generator import OutputGenerator


def main():
    parser = argparse.ArgumentParser(
        description="Requirements Analysis and Task Decomposition System"
    )
    parser.add_argument(
        "--input",
        required=True,
        help="Path to input JSON file containing requirements"
    )
    parser.add_argument(
        "--output-dir",
        default="output",
        help="Directory to store output files (default: output)"
    )
    
    args = parser.parse_args()
    
    # Load input
    input_path = Path(args.input)
    if not input_path.exists():
        print(f"Error: Input file not found: {input_path}")
        sys.exit(1)
    
    with open(input_path, 'r') as f:
        input_data = json.load(f)
    
    # Create output directory
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Process requirements
    print("Processing requirements...")
    processor = RequirementsProcessor()
    requirements_context = processor.process(input_data)
    
    # Decompose tasks
    print("Decomposing tasks...")
    decomposer = TaskDecomposer()
    task_decomposition = decomposer.decompose(requirements_context)
    
    # Generate output
    print("Generating output...")
    generator = OutputGenerator()
    generator.generate(task_decomposition, output_dir)
    
    print(f"Output generated in: {output_dir}")
    print("Done!")


if __name__ == "__main__":
    main()

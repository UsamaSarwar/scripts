#!/usr/bin/env python3
"""
Script Template
Brief description of what this script does.

Author: Your Name
Created: Date
License: MIT
"""

import argparse
import logging
import sys
from typing import Optional


def setup_logging(verbose: bool = False) -> None:
    """Set up logging configuration."""
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(
        level=level,
        format='%(asctime)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )


def main_function(input_param: str, verbose: bool = False) -> Optional[str]:
    """
    Main function that does the actual work.
    
    Args:
        input_param (str): Description of the input parameter
        verbose (bool): Enable verbose logging
    
    Returns:
        Optional[str]: Description of return value
    
    Raises:
        ValueError: When input is invalid
        Exception: When something goes wrong
    """
    logger = logging.getLogger(__name__)
    
    try:
        logger.info(f"Processing: {input_param}")
        
        # Your main logic here
        result = f"Processed: {input_param}"
        
        logger.info("Processing completed successfully")
        return result
        
    except Exception as e:
        logger.error(f"Error during processing: {e}")
        raise


def parse_arguments() -> argparse.Namespace:
    """Parse command line arguments."""
    parser = argparse.ArgumentParser(
        description="Description of what your script does",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python3 %(prog)s "example input"
  python3 %(prog)s "example input" --verbose
        """
    )
    
    parser.add_argument(
        'input',
        help='Description of the input argument'
    )
    
    parser.add_argument(
        '--verbose', '-v',
        action='store_true',
        help='Enable verbose output'
    )
    
    parser.add_argument(
        '--output', '-o',
        help='Output file path (optional)'
    )
    
    return parser.parse_args()


def main() -> None:
    """Main entry point of the script."""
    try:
        # Parse arguments
        args = parse_arguments()
        
        # Setup logging
        setup_logging(args.verbose)
        logger = logging.getLogger(__name__)
        
        logger.info("Script started")
        
        # Run main function
        result = main_function(args.input, args.verbose)
        
        # Handle output
        if result:
            if args.output:
                with open(args.output, 'w') as f:
                    f.write(result)
                logger.info(f"Result saved to: {args.output}")
            else:
                print(result)
        
        logger.info("Script completed successfully")
        
    except KeyboardInterrupt:
        print("\n⚠️  Script interrupted by user")
        sys.exit(1)
    except Exception as e:
        logging.error(f"Script failed: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()

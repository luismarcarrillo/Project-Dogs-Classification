# -*- coding: utf-8 -*-
import argparse

def get_input_args():
    """
    Retrieves and parses the 3 command line arguments provided by the user when
    they run the program from a terminal window.
    Returns:
        parse_args() - object with:
            .dir (str)      -> images folder path
            .arch (str)     -> CNN model architecture
            .dogfile (str)  -> dog names file path
    """
    # Create Parse using ArgumentParser
    parser = argparse.ArgumentParser(
        description="Classify pet images using a pretrained CNN model."
    )

    # 1) Image Folder --dir
    parser.add_argument(
        "--dir",
        type=str,
        default="pet_images/",
        help="Directory with pet images (default: pet_images/)"
    )

    # 2) CNN Model Architecture --arch
    parser.add_argument(
        "--arch",
        type=str,
        default="vgg",
        choices=["vgg", "alexnet", "resnet"],
        help="CNN model architecture: vgg | alexnet | resnet (default: vgg)"
    )

    # 3) Dog Names File --dogfile
    parser.add_argument(
        "--dogfile",
        type=str,
        default="dognames.txt",
        help="Text file with dog names (default: dognames.txt)"
    )

    # Return parsed arguments
    return parser.parse_args()

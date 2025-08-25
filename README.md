# Image Dataset Creator

![Language](https://img.shields.io/badge/Language-Python-yellow.svg)
![Data Source](https://img.shields.io/badge/Data%20Source-DuckDuckGo-green.svg)
![Libraries](https://img.shields.io/badge/Libraries-ddgs%20%7C%20Pillow%20%7C%20Requests-blue.svg)
![Requires](https://img.shields.io/badge/Requires-Pillow%20%7C%20Requests-orange.svg)
![Platform](https://img.shields.io/badge/Platform-Cross--Platform-lightgrey.svg)
![Environment](https://img.shields.io/badge/Environment-Local-lightgrey.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)


This project provides a Python script to automatically download images from the internet and structure them into a dataset for use in machine learning projects. The script uses DuckDuckGo Search to find images, downloads them, and then splits them into training and validation sets.

## Features

* **Automated Image Scraping**: Downloads a specified number of images based on search terms.
* **Custom Classes**: Easily configurable to download images for any set of classes you define.
* **Dataset Structuring**: Automatically creates a directory structure (`dataset/train/class_name`, `dataset/validation/class_name`) compatible with most deep learning frameworks.
* **Automatic Splitting**: Splits the downloaded images into training and validation sets based on a defined ratio.
* **Multi-language Support**: The script is available with comments in both English and Portuguese.

## How to Use

### 1. Prerequisites

Make sure you have Python and pip installed on your system. This script is best run in a local environment to avoid potential network restrictions found in cloud-based environments.

### 2. Installation

Clone this repository and install the necessary Python libraries by running the following command in your terminal:

```bash
pip install -q ddgs requests Pillow
```

### 3. Configuration

Before running the script, you can customize it for your specific needs:

* **Define Your Classes**: Open the script file and modify the CLASSES list to include the names of the categories you want for your dataset.

```python
CLASSES = ['your_class_1', 'your_class_2', 'your_class_3']
```

* **Set Search Terms**: Adjust the `SEARCH_TERMS` dictionary to provide the specific search queries for each of your classes. Using descriptive terms like "product photo" can help improve the quality of the downloaded images.

```python
SEARCH_TERMS = {
    'your_class_1': 'search query for class 1',
    'your_class_2': 'search query for class 2',
    'your_class_3': 'search query for class 3'
}
```

* **Adjust Validation Split**: You can change the `VALIDATION_SPLIT` variable to control the percentage of images that will be moved to the validation set.

```python
VALIDATION_SPLIT = 0.2 # 20% for validation
```

### 4. Execution
Run the script from your terminal:
```bash
python dataset-creator.py
```

The script will create a `dataset` folder in the same directory, with the images organized into `train` and `validation` subfolders.

### File Descriptions:
* [dataset-creator.py](dataset-creator.py): The dataset creation script with comments in English.

* [dataset-creator.pt-br.py](dataset-creator.pt-br.py): The same dataset creation script, but with comments in Brazilian Portuguese.

### Contributing

Contributions are welcome! If you have any suggestions or improvements, feel free to open an issue or submit a pull request.

## 👨‍💻 Author

<img 
  align=left 
  margin=10 
  width=80 
  src="https://avatars.githubusercontent.com/u/188269406"
/>
<p>&nbsp&nbsp&nbsp&nbspLuciano Grossi<br/><br/>
    &nbsp&nbsp&nbsp
    <a href="https://github.com/grossitech"><img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub"></a>
    <a href="https://twitter.com/lucianogrossi"><img src="https://img.shields.io/badge/Twitter-1DA1F2?style=for-the-badge&logo=twitter&logoColor=white" alt="Twitter"></a>
    <a href="https://www.linkedin.com/in/lucianogrossi"><img src="https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"></a>
</p>

---

## 📜 License

This project is under the MIT License. See the [LICENSE](LICENSE) file for more details.
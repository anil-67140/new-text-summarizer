import setuptools

with open("README.md", "r", encoding="utf-8") as f:
    long_description = f.read()


__version__ = "0.0.1"

REPO_NAME = "nlp-end-to-end-summarization"
AUTHOR_USER_NAME = "anil-67140"
SRC_REPO = "textSummarizer"
AUTHOR_EMAIL = ""   # add your email here if you want


setuptools.setup(
    name=SRC_REPO,
    version=__version__,
    author=AUTHOR_USER_NAME,
    author_email=AUTHOR_EMAIL,
    description="End-to-end NLP text summarization using fine-tuned DistilBART",
    long_description=long_description,
    long_description_content_type="text/markdown",   # FIXED: was long_description_content (missing _type)
    url=f"https://github.com/{AUTHOR_USER_NAME}/{REPO_NAME}",
    project_urls={
        "Bug Tracker": f"https://github.com/{AUTHOR_USER_NAME}/{REPO_NAME}/issues",
    },
    package_dir={"": "src"},
    packages=setuptools.find_packages(where="src"),
    python_requires=">=3.10",
)
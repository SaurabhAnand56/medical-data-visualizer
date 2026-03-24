# Contributing to Medical Data Visualizer

Thank you for your interest in contributing! Here are some guidelines to help you get started.

## Getting Started

1. **Fork the repository** on GitHub
2. **Clone your fork** locally:
   ```bash
   git clone https://github.com/yourusername/medical-data-visualizer.git
   cd medical-data-visualizer
   ```
3. **Create a virtual environment**:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```
4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Making Changes

1. **Create a new branch** for your feature or fix:
   ```bash
   git checkout -b feature/your-feature-name
   ```
2. **Make your changes** and commit them with clear messages:
   ```bash
   git commit -am "Add your descriptive commit message"
   ```
3. **Run tests** to ensure everything works:
   ```bash
   python test_main.py
   ```
4. **Push to your fork**:
   ```bash
   git push origin feature/your-feature-name
   ```

## Submitting a Pull Request

1. Go to the original repository on GitHub
2. Click "New Pull Request"
3. Select your fork and branch
4. Fill in the PR description with details about your changes
5. Submit the pull request

## Code Style Guidelines

- Follow [PEP 8](https://www.python.org/dev/peps/pep-0008/) Python style guidelines
- Use meaningful variable and function names
- Add docstrings to functions
- Keep functions focused and modular

## Testing

- All new features should include tests
- Ensure all existing tests pass before submitting a PR
- Run `python test_main.py` to verify functionality

## Issues

- Check existing issues before creating a new one
- Provide clear descriptions and examples
- Include relevant error messages or screenshots

## Questions?

Feel free to open an issue or discussion if you have questions or need clarification.

Thank you for contributing!

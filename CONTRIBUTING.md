# Contributing to AI Vehicle Comparator

Thank you for your interest in contributing to the AI Vehicle Comparator project! 🎉

## 🤝 How to Contribute

### Prerequisites
- Python 3.8 or higher
- Git
- OpenAI API key (for testing)

### Setting Up Development Environment

1. **Fork the repository**
   ```bash
   git clone https://github.com/yourusername/ai-vehicle-comparator.git
   cd ai-vehicle-comparator
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   pip install -r requirements-dev.txt  # Development dependencies
   ```

4. **Set up environment variables**
   ```bash
   cp .env.example .env
   # Edit .env and add your OpenAI API key
   ```

### 🐛 Reporting Bugs

When reporting bugs, please include:
- **Description**: Clear description of the issue
- **Steps to reproduce**: Detailed steps to reproduce the bug
- **Expected behavior**: What you expected to happen
- **Actual behavior**: What actually happened
- **Environment**: OS, Python version, browser (if applicable)
- **Screenshots**: If applicable

### 💡 Suggesting Features

We welcome feature suggestions! Please:
- Check if the feature already exists or is planned
- Open an issue with the "enhancement" label
- Describe the feature and its benefits
- Include mockups or examples if applicable

### 🔧 Development Guidelines

#### Code Style
- Follow PEP 8 style guide
- Use Black for code formatting: `black .`
- Use isort for import sorting: `isort .`
- Maximum line length: 88 characters

#### Commit Messages
Follow conventional commits format:
```
type(scope): description

[optional body]

[optional footer]
```

Types:
- `feat`: New features
- `fix`: Bug fixes
- `docs`: Documentation changes
- `style`: Code style changes
- `refactor`: Code refactoring
- `test`: Adding tests
- `chore`: Maintenance tasks

Examples:
```
feat(agents): add new finance expert agent
fix(ui): resolve typing effect bug
docs(readme): update installation instructions
```

#### Pull Request Process

1. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make your changes**
   - Write clean, documented code
   - Add tests if applicable
   - Update documentation

3. **Test your changes**
   ```bash
   # Run the app locally
   streamlit run app.py
   
   # Check code style
   black --check .
   isort --check .
   flake8 .
   ```

4. **Commit and push**
   ```bash
   git add .
   git commit -m "feat: add new feature"
   git push origin feature/your-feature-name
   ```

5. **Create Pull Request**
   - Fill out the PR template
   - Link related issues
   - Add screenshots/demos if applicable

### 🧪 Testing

#### Manual Testing
- Test the app with different types of questions
- Verify all agent responses work correctly
- Check UI responsiveness
- Test error handling scenarios

#### Running Tests
```bash
# Run basic import tests
python -c "import streamlit; import crewai; print('✅ Tests passed')"

# Run the application
streamlit run app.py
```

### 📝 Documentation

When adding features:
- Update README.md if needed
- Add inline code comments
- Update docstrings
- Consider adding examples

### 🚀 Release Process

1. Update version numbers
2. Update CHANGELOG.md
3. Create release branch
4. Test thoroughly
5. Merge to main
6. Create GitHub release
7. Deploy to production

### 💬 Communication

- **GitHub Issues**: Bug reports and feature requests
- **GitHub Discussions**: Questions and general discussion
- **Pull Requests**: Code reviews and collaboration

### 🎯 Areas for Contribution

We especially welcome contributions in:
- **New AI Agents**: Finance, Health, Education experts
- **UI/UX Improvements**: Better responsive design
- **Performance**: Faster response times
- **Testing**: Automated test coverage
- **Documentation**: Tutorials and guides
- **Accessibility**: Screen reader support, keyboard navigation

### 📋 Development Tasks

Check our [GitHub Issues](https://github.com/yourusername/ai-vehicle-comparator/issues) for:
- 🐛 `bug` - Bug fixes needed
- 💡 `enhancement` - New features
- 📚 `documentation` - Docs improvements
- 🆘 `help wanted` - Good for newcomers
- 🔰 `good first issue` - Perfect for beginners

### ⚖️ Code of Conduct

This project follows the [Contributor Covenant Code of Conduct](https://www.contributor-covenant.org/version/2/1/code_of_conduct/). By participating, you agree to uphold this code.

### 🙏 Recognition

Contributors will be recognized in:
- README.md contributors section
- Release notes
- GitHub contributors page

Thank you for helping make AI Vehicle Comparator better! 🌟
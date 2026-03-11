# 🔍 Fake News Detection System

A comprehensive web application that uses machine learning to detect fake news articles. The system combines a powerful Flask backend with an intuitive web interface to identify and analyze potentially misleading content.

![Python](https://img.shields.io/badge/Python-3.13-blue?style=flat-square&logo=python)
![Flask](https://img.shields.io/badge/Flask-2.3.3-green?style=flat-square&logo=flask)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.8.0-orange?style=flat-square&logo=scikit-learn)
![License](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)

---

## ✨ Features

- 🤖 **Machine Learning Detection**: Uses TfidfVectorizer and trained ML models to classify news articles
- 🎨 **Modern UI**: Responsive, animated web interface with smooth transitions and pop effects
- 📊 **Prediction Confidence**: Shows confidence scores for each prediction
- 📜 **History Tracking**: Stores all predictions in Neon PostgreSQL for future reference
- 🔌 **REST API**: Complete API endpoints for integration with other applications
- 🎭 **Beautiful Design**: Custom CSS with gradients, animations, and responsive layout
- 🌐 **CORS Support**: Enable cross-origin requests for frontend applications
- 📱 **Fully Responsive**: Works seamlessly on desktop, tablet, and mobile devices

---

## 🛠️ Tech Stack

### Backend
- **Framework**: Flask 2.3.3
- **Database**: Neon PostgreSQL with SQLAlchemy ORM
- **ML Libraries**: scikit-learn 1.8.0, pandas 3.0.0
- **CORS**: Flask-CORS 4.0.0
- **Language**: Python 3.13

### Frontend
- **HTML5**: Semantic markup
- **CSS3**: Gradients, animations, transitions, responsive design
- **JavaScript**: Vanilla JS for interactivity
- **Design**: Card-based layout with purple color scheme (#502F4C, #70587C, #C8B8DB, #F9F4F5)

### Color Palette
- **Primary Dark**: `#000000` (Black)
- **Accent Dark**: `#502F4C` (Dark Purple)
- **Accent Mid**: `#70587C` (Medium Purple)
- **Accent Light**: `#C8B8DB` (Light Purple)
- **Background**: `#F9F4F5` (Very Light Purple)

---

## 📋 Project Structure

```
Project/
├── app.py                          # Flask application entry point
├── config.py                       # Configuration settings
├── requirements.txt                # Python dependencies
├── train_model.py                  # Model training script
├── database/
│   ├── __init__.py
│   ├── db.py                      # Database initialization
│   └── models.py                  # SQLAlchemy data models
├── models/
│   ├── __init__.py
│   └── predict.py                 # Prediction logic
├── routes/
│   ├── __init__.py
│   ├── detection.py               # API prediction endpoint
│   └── history.py                 # API history endpoints
├── dataset/
│   ├── Fake.csv                  # Fake news dataset
│   └── True.csv                  # Real news dataset
└── frontend/
    ├── index.html                # Home page with animations
    ├── about.html                # About page with features
    ├── detect.html               # Detection form page
    ├── history.html              # Prediction history page
    ├── api-landing.html          # API documentation page
    └── assets/
        ├── css/
        │   └── styles.css         # Global styles with animations
        └── js/
            ├── detect.js          # Detection form logic
            ├── history.js         # History page logic
            └── details.js         # Details page logic
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.13 or higher
- pip (Python package manager)
- Git

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/fake-news-detection.git
   cd fake-news-detection
   ```

2. **Create a virtual environment**
   ```bash
   # Windows
   python -m venv projectenv
   projectenv\Scripts\activate
   
   # macOS/Linux
   python3 -m venv projectenv
   source projectenv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Train the model (if needed)**
   ```bash
   python train_model.py
   ```

5. **Run the application**
   ```bash
   python app.py
   ```

6. **Access the application**
   - Open your browser and navigate to:
     - **Home Page**: `http://127.0.0.1:5000/frontend/index.html`
     - **API Landing**: `http://127.0.0.1:5000/`
     - **Detect News**: `http://127.0.0.1:5000/frontend/detect.html`
     - **View History**: `http://127.0.0.1:5000/frontend/history.html`
     - **About**: `http://127.0.0.1:5000/frontend/about.html`

---

## 📡 API Documentation

### Base URL
```
http://127.0.0.1:5000/api
```

### Health Check
- **Endpoint**: `GET /api/health`
- **Description**: Check if the API is running
- **Response**:
  ```json
  {
    "status": "healthy"
  }
  ```

### Predict News Article
- **Endpoint**: `POST /api/detection/predict`
- **Description**: Predict whether an article is FAKE or REAL
- **Content-Type**: `application/json`
- **Request Body**:
  ```json
  {
    "text": "Article content here..."
  }
  ```
- **Response**:
  ```json
  {
    "prediction": "REAL",
    "confidence": 95.5
  }
  ```
- **Example cURL**:
  ```bash
  curl -X POST http://127.0.0.1:5000/api/detection/predict \
    -H "Content-Type: application/json" \
    -d '{"text": "Your article text here"}'
  ```

### Get All History
- **Endpoint**: `GET /api/history`
- **Description**: Retrieve all prediction records
- **Response**:
  ```json
  [
    {
      "id": 1,
      "text": "Article content...",
      "prediction": "FAKE",
      "confidence": 87.3,
      "timestamp": "2026-02-03T10:30:00"
    }
  ]
  ```

### Delete History Record
- **Endpoint**: `DELETE /api/history/<id>`
- **Description**: Delete a specific prediction record
- **Response**:
  ```json
  {
    "message": "Record deleted successfully"
  }
  ```

---

## 🎨 Features Walkthrough

### Home Page
- Hero section with call-to-action
- Smooth fade-in animations
- Quick navigation to detection page
- Responsive design

### Detection Page
- Clean article input form
- Real-time prediction
- Confidence score display
- Prediction result feedback
- Pop animation effects on cards

### History Page
- View all past predictions
- Individual record cards with pop effects
- Delete predictions
- Confidence score history
- Timestamp tracking

### API Documentation
- Comprehensive endpoint documentation
- Quick test functionality
- Live API testing interface
- All endpoints with request/response examples

### About Page
- Project overview and features
- Process explanation with steps
- Technology stack showcase
- Feature checklist
- Call-to-action section

---

## 🔧 Configuration

### Development vs Production

Edit `config.py` to switch between configurations:

```python
# Development (default)
FLASK_ENV=development
DEBUG=True
NEON_DATABASE_URL=postgresql://<user>:<password>@<your-endpoint>/<db>?sslmode=require

# Production
FLASK_ENV=production
DEBUG=False
NEON_DATABASE_URL=postgresql://<user>:<password>@<your-endpoint>/<db>?sslmode=require
```

### Running in Different Modes

```bash
# Development (with auto-reload)
python app.py

# Production
export FLASK_ENV=production
python app.py
```

---

## 📊 Machine Learning Model

### Training Data
- **Fake News**: `dataset/Fake.csv`
- **Real News**: `dataset/True.csv`

### Model Pipeline
1. **Vectorization**: TfidfVectorizer for text feature extraction
2. **Classification**: Trained machine learning model
3. **Confidence**: Probability-based confidence scores

### Training
```bash
python train_model.py
```

---

## 🎯 Usage Examples

### Using the Web Interface
1. Navigate to detection page
2. Paste or type an article
3. Click "Predict"
4. View result and confidence score
5. Check history page for all predictions

### Using the REST API
```python
import requests

url = "http://127.0.0.1:5000/api/detection/predict"
article = "Your article text here..."
response = requests.post(url, json={"text": article})
result = response.json()
print(f"Prediction: {result['prediction']}")
print(f"Confidence: {result['confidence']}%")
```

---

## 🎨 UI/UX Highlights

- **Animations**: Fade-in, pulse, bounce, slide effects
- **Hover Effects**: All cards pop out with scale transforms
- **Responsive Grid**: Auto-adjusts for different screen sizes
- **Color Consistency**: Purple-based palette throughout
- **Accessibility**: Semantic HTML, good color contrast
- **Performance**: Smooth 60fps animations

---

## 🐛 Troubleshooting

### Issue: ModuleNotFoundError
```bash
pip install -r requirements.txt
```

### Issue: Database connection failed
Verify your `NEON_DATABASE_URL`/`DATABASE_URL` value and ensure SSL is enabled (`sslmode=require`):
```bash
# PowerShell (Windows)
echo $env:NEON_DATABASE_URL

# macOS/Linux
echo $NEON_DATABASE_URL
python app.py
```

### Issue: Port already in use
Change port in `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Change 5000 to 5001
```

### Issue: CORS errors
Ensure Flask-CORS is installed:
```bash
pip install Flask-CORS==4.0.0
```

---

## 📈 Performance

- **API Response Time**: < 100ms
- **Database Queries**: Optimized with SQLAlchemy
- **Frontend Load Time**: < 2s
- **Animation Performance**: 60fps smooth transitions

---

## 🔐 Security Features

- CORS protection enabled
- Input validation on all endpoints
- SQL injection prevention via ORM
- XSS protection in templates
- Secure error handling

---

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. **Fork the repository**
   ```bash
   git clone https://github.com/yourusername/fake-news-detection.git
   ```

2. **Create a feature branch**
   ```bash
   git checkout -b feature/amazing-feature
   ```

3. **Commit your changes**
   ```bash
   git commit -m 'Add amazing feature'
   ```

4. **Push to the branch**
   ```bash
   git push origin feature/amazing-feature
   ```

5. **Open a Pull Request**

### Code Style
- Follow PEP 8 for Python code
- Use meaningful variable names
- Add comments for complex logic
- Test before submitting PR

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 👨‍💻 Author

**Your Name**
- GitHub: [@yourusername](https://github.com/yourusername)
- Email: your.email@example.com

---

## 🙏 Acknowledgments

- scikit-learn community for excellent ML tools
- Flask documentation and community
- Dataset sources and contributors
- Everyone who contributed ideas and feedback

---

## 📞 Support

For support, email your.email@example.com or open an issue on GitHub.

---

## 🎓 What You'll Learn

- Flask web development
- Machine learning classification
- REST API design
- Database management with SQLAlchemy
- Frontend development with HTML/CSS/JS
- Responsive web design
- Animation and transitions

---

## 🗺️ Roadmap

- [ ] Add user authentication
- [ ] Implement caching for faster predictions
- [ ] Add more ML models for comparison
- [ ] Mobile app (React Native)
- [ ] Advanced analytics dashboard
- [ ] Admin panel
- [ ] Export predictions as PDF/CSV

---

## 📚 Resources

- [Flask Documentation](https://flask.palletsprojects.com/)
- [scikit-learn Guide](https://scikit-learn.org/)
- [SQLAlchemy ORM](https://docs.sqlalchemy.org/)
- [MDN Web Docs](https://developer.mozilla.org/)

---

Made with ❤️ for news authenticity

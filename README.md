# 🔮 ORACLE LENS: THE DAWN OF REAL-TIME DIVINATION

A cutting-edge real-time object detection web application powered by YOLOv8 that transforms your webcam into an intelligent vision system. Experience the future of AI-powered detection with lightning-fast processing and seamless web interface.

![Oracle Lens Demo](https://img.shields.io/badge/Status-Active-brightgreen) ![Python](https://img.shields.io/badge/Python-3.8+-blue) ![React](https://img.shields.io/badge/React-18+-61DAFB) ![YOLOv8](https://img.shields.io/badge/YOLOv8-Ultralytics-orange)

## 🌟 Features

- **⚡ Ultra-Fast Detection**: Real-time object detection at 3.3 FPS (every 0.3 seconds)
- **📸 Manual Capture**: High-quality detection downloads with timestamped filenames
- **🎯 Advanced AI**: Powered by YOLOv8n model with 80+ object classes
- **💎 Modern UI**: Sleek, responsive interface with glassmorphism design
- **🔄 Dual Quality System**: Optimized for both real-time streaming and high-quality captures
- **📊 Live Statistics**: Real-time FPS counter and detection metrics
- **🛡️ Error Handling**: Comprehensive error management and recovery

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- Node.js 16 or higher
- Webcam access
- Modern web browser

### Backend Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/oracle-lens.git
   cd oracle-lens
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install flask flask-cors ultralytics opencv-python numpy
   ```

4. **Run the Flask server**
   ```bash
   python app.py
   ```
   Server will start at `http://127.0.0.1:5000`

### Frontend Setup

1. **Navigate to frontend directory**
   ```bash
   cd frontend  # or wherever your React files are
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

3. **Start the development server**
   ```bash
   npm start
   ```
   Application will open at `http://localhost:3000`

## 🏗️ Project Structure

```
oracle-lens/
├── app.py                 # Flask backend server
├── requirements.txt       # Python dependencies
├── frontend/
│   ├── src/
│   │   ├── App.js        # Main React component
│   │   ├── App.css       # Styling
│   │   └── index.js      # React entry point
│   ├── public/
│   └── package.json      # Node dependencies
├── README.md
└── LICENSE
```

## 🔧 API Endpoints

### `/detect` (POST)
- **Purpose**: Real-time detection processing
- **Input**: Image file (form-data)
- **Output**: Annotated image with bounding boxes
- **Quality**: Optimized for speed (70% JPEG quality)

### `/download` (POST)
- **Purpose**: High-quality manual captures
- **Input**: Image file (form-data)
- **Output**: High-quality annotated image for download
- **Quality**: Maximum quality (95% JPEG quality)

### `/health` (GET)
- **Purpose**: Service health check
- **Output**: JSON status response

### `/model-info` (GET)
- **Purpose**: Model information
- **Output**: Available classes and model details

## 🎮 How to Use

1. **Start Detection**: Click "Start Fast Detection" to begin webcam streaming
2. **Automatic Detection**: Watch real-time object detection at 3.3 FPS
3. **Manual Capture**: Click "MANUAL CAPTURE" to download high-quality detection images
4. **Monitor Stats**: View live FPS, frame count, and processing status
5. **Stop Detection**: Click "Stop Detection" to end the session

## 🔍 Detected Objects

The YOLOv8n model can detect 80 different object classes including:
- **People**: person
- **Vehicles**: car, truck, bus, motorcycle, bicycle
- **Animals**: cat, dog, horse, cow, sheep, bird
- **Objects**: bottle, cup, laptop, phone, book, chair
- And many more...

## ⚡ Performance Optimizations

- **Fast Intervals**: 300ms capture intervals for responsive detection
- **Dual Quality System**: Low quality for streaming, high quality for downloads
- **Confidence Thresholds**: Optimized detection thresholds (0.25 real-time, 0.3 download)
- **Async Processing**: Non-blocking operations for smooth user experience
- **Memory Management**: Automatic cleanup of temporary files

## 🛠️ Technical Stack

### Backend
- **Flask**: Lightweight web framework
- **Ultralytics YOLOv8**: State-of-the-art object detection
- **OpenCV**: Computer vision processing
- **NumPy**: Numerical computing

### Frontend
- **React**: Modern UI framework with hooks
- **Canvas API**: Real-time image display
- **MediaDevices API**: Webcam access
- **Fetch API**: Backend communication

## 🎨 UI Features

- **Glassmorphism Design**: Modern translucent interface
- **Responsive Layout**: Works on desktop and mobile
- **Dark Theme**: Easy on the eyes
- **Gradient Animations**: Smooth visual effects
- **Real-time Stats**: Live performance monitoring
- **Error Handling**: User-friendly error messages

## 🚨 Troubleshooting

### Common Issues

1. **Webcam Access Denied**
   - Allow camera permissions in browser
   - Check if other applications are using the camera

2. **Model Loading Error**
   - Ensure internet connection for initial download
   - Check Python dependencies are installed

3. **Slow Performance**
   - Close other resource-intensive applications
   - Ensure good lighting for better detection

4. **CORS Issues**
   - Verify both frontend and backend are running
   - Check that backend URL is correct in frontend

### Debug Mode

Open browser console (F12) to view detailed logs:
- Processing status messages
- Performance metrics
- Error details

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Ultralytics** for the incredible YOLOv8 model
- **OpenCV** community for computer vision tools
- **React** team for the amazing framework
- **Flask** for the simple yet powerful web framework

## 📞 Support

If you encounter any issues or have questions:
- Open an issue on GitHub
- Check the troubleshooting section
- Review the debug console for error messages

---

**⚡ Made with AI and passion for computer vision**

*Transform your webcam into an intelligent eye with Oracle Lens!*
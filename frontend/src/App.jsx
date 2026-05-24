import { useEffect, useState } from "react";
import {
  MapContainer,
  TileLayer,
  Marker,
  Popup,
} from "react-leaflet";

import "leaflet/dist/leaflet.css";

import L from "leaflet";

delete L.Icon.Default.prototype._getIconUrl;

L.Icon.Default.mergeOptions({
  iconRetinaUrl:
    "https://unpkg.com/leaflet@1.9.4/dist/images/marker-icon-2x.png",
  iconUrl:
    "https://unpkg.com/leaflet@1.9.4/dist/images/marker-icon.png",
  shadowUrl:
    "https://unpkg.com/leaflet@1.9.4/dist/images/marker-shadow.png",
});

function App() {

  const [selectedDisaster, setSelectedDisaster] = useState("Flood");

  const [disasterData, setDisasterData] = useState([]);

  const [liveAlert, setLiveAlert] = useState(null);

  useEffect(() => {

    fetch("http://127.0.0.1:8000/disasters")
      .then((res) => res.json())
      .then((data) => setDisasterData(data))
      .catch((err) => console.log(err));

    const socket = new WebSocket(
      "ws://127.0.0.1:8000/ws/alerts"
    );

    socket.onmessage = (event) => {

      const data = JSON.parse(event.data);

      setLiveAlert(data);
    };

    return () => socket.close();

  }, []);

  const filteredData = disasterData.filter(
    (point) => point.type === selectedDisaster
  );

  return (
    <div className="h-screen w-screen bg-[#0B1120] text-white overflow-hidden">

      {liveAlert && (

        <div className="absolute top-4 left-1/2 -translate-x-1/2 z-[2000] bg-red-600 px-6 py-3 rounded-xl shadow-xl animate-pulse">

          <h2 className="font-bold text-lg">
            {liveAlert.message}
          </h2>

          <p className="text-sm">
            Severity: {liveAlert.severity}
          </p>

        </div>

      )}

      {/* Navbar */}
      <div className="h-16 bg-[#111827] border-b border-gray-700 flex items-center justify-between px-6">

        <h1 className="text-2xl font-bold">
          AI Disaster Prediction System
        </h1>

        <div className="flex gap-3">

          <button className="bg-red-600 px-4 py-2 rounded-lg">
            Emergency Alerts
          </button>

          <button className="bg-blue-600 px-4 py-2 rounded-lg">
            Live Monitoring
          </button>

        </div>
      </div>

      {/* Main Layout */}
      <div className="flex h-[calc(100vh-64px)]">

        {/* Sidebar */}
        <div className="w-80 bg-[#111827] border-r border-gray-700 p-5 overflow-y-auto">

          <h2 className="text-xl font-semibold mb-5">
            Disaster Categories
          </h2>

          <div className="flex flex-col gap-3">

            {[
              "Flood",
              "Earthquake",
              "Wildfire",
              "Cyclone",
            ].map((item) => (

              <button
                key={item}
                onClick={() => setSelectedDisaster(item)}
                className={`p-3 rounded-lg text-left transition ${
                  selectedDisaster === item
                    ? "bg-blue-600"
                    : "bg-[#1F2937] hover:bg-[#374151]"
                }`}
              >
                {item}
              </button>

            ))}

          </div>

          {/* AI Status */}
          <div className="bg-[#1F2937] rounded-xl p-5 mt-6">

            <h3 className="text-lg font-semibold mb-3">
              AI Monitoring Status
            </h3>

            <div className="space-y-4">

              <div>

                <div className="flex justify-between mb-1">
                  <span>Prediction Accuracy</span>
                  <span>94%</span>
                </div>

                <div className="w-full h-3 bg-gray-700 rounded-full overflow-hidden">
                  <div className="bg-green-500 h-full w-[94%]"></div>
                </div>

              </div>

              <div>

                <div className="flex justify-between mb-1">
                  <span>Data Stream Health</span>
                  <span>88%</span>
                </div>

                <div className="w-full h-3 bg-gray-700 rounded-full overflow-hidden">
                  <div className="bg-blue-500 h-full w-[88%]"></div>
                </div>

              </div>

            </div>

          </div>

          {/* Live Reports */}
          <div className="mt-6">

            <h3 className="text-lg font-semibold mb-4">
              Live AI Reports
            </h3>

            <div className="space-y-4">

              {filteredData.map((report) => (

                <div
                  key={report.id}
                  className="bg-[#1F2937] p-4 rounded-xl border border-gray-700"
                >

                  <div className="flex justify-between items-center">

                    <h4 className="font-bold text-lg">
                      {report.city}
                    </h4>

                    <span
                      className={`px-3 py-1 rounded-full text-sm ${
                        report.risk === "HIGH"
                          ? "bg-red-600"
                          : "bg-yellow-500 text-black"
                      }`}
                    >
                      {report.risk}
                    </span>

                  </div>

                  <p className="text-gray-400 mt-2 text-sm">
                    {report.status}
                  </p>

                  <div className="mt-3 text-sm">

                    AI Confidence:

                    <span className="text-green-400 ml-2 font-semibold">
                      {report.confidence}
                    </span>

                  </div>

                </div>

              ))}

            </div>

          </div>

        </div>

        {/* Map Section */}
        <div className="flex-1 relative">

          <MapContainer
            center={[22.5937, 78.9629]}
            zoom={3}
            className="h-full w-full z-0"
          >

            <TileLayer
              attribution="&copy; OpenStreetMap contributors"
              url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
            />

            {filteredData.map((point) => (

              <Marker
                key={point.id}
                position={[point.lat, point.lng]}
              >

                <Popup>

                  <div>

                    <h2>
                      <strong>{point.city}</strong>
                    </h2>

                    <p>
                      Disaster: {point.type}
                    </p>

                    <p>
                      Risk Level: {point.risk}
                    </p>

                    <p>
                      AI Confidence: {point.confidence}
                    </p>

                  </div>

                </Popup>

              </Marker>

            ))}

          </MapContainer>

          {/* Floating Monitoring Panel */}
          <div className="absolute top-6 right-6 bg-[#111827]/90 backdrop-blur-md p-5 rounded-xl border border-gray-700 w-72 z-[1000]">

            <h3 className="text-lg font-semibold mb-3">
              Real-Time Monitoring
            </h3>

            <div className="space-y-3 text-sm">

              <div className="flex justify-between">
                <span>Satellite Feeds</span>
                <span className="text-green-400">
                  ACTIVE
                </span>
              </div>

              <div className="flex justify-between">
                <span>Seismic Sensors</span>
                <span className="text-green-400">
                  ACTIVE
                </span>
              </div>

              <div className="flex justify-between">
                <span>Weather APIs</span>
                <span className="text-green-400">
                  ACTIVE
                </span>
              </div>

              <div className="flex justify-between">
                <span>Social Pulse AI</span>
                <span className="text-yellow-400">
                  ANALYZING
                </span>
              </div>

            </div>

          </div>

        </div>

      </div>

    </div>
  );
}

export default App;
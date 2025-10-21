import { useEffect, useState } from 'react';
import { LineChart, Line, CartesianGrid, XAxis, YAxis, Tooltip, Legend, ResponsiveContainer } from 'recharts';

export default function ClimateDashboard() {
  const [data, setData] = useState([]);
  const [loading, setLoading] = useState(true);
  const [selectedCity, setSelectedCity] = useState('all');
  const [cities, setCities] = useState([]);

  useEffect(() => {
    fetch('http://localhost:5000/api/dados')
      .then((res) => res.json())
      .then((data) => {
        console.log('Dados recebidos:', data);
        setData(data);
        // Extrair cidades únicas
        const uniqueCities = [...new Set(data.map(item => item.city))];
        console.log('Cidades encontradas:', uniqueCities);
        setCities(uniqueCities);
        setLoading(false);
      })
      .catch((err) => {
        console.error('Erro ao carregar dados:', err);
        setLoading(false);
      });
  }, []);

  if (loading) return <p className='text-center mt-10 text-gray-500'>Carregando dados...</p>;

  // Filtrar dados por cidade
  const filteredData = selectedCity === 'all' ? data : data.filter(item => item.city === selectedCity);

  return (
    <div className='min-h-screen bg-gray-50 p-6'>
      <h1 className='text-3xl font-bold mb-6 text-center text-blue-800'>🌦️ ClimaBR Analytics Dashboard</h1>
      
      {/* Seletor de cidade */}
      <div className='mb-6 text-center'>
        <select 
          value={selectedCity} 
          onChange={(e) => setSelectedCity(e.target.value)}
          className='px-4 py-2 border rounded-lg bg-white'
        >
          <option value='all'>Todas as Cidades</option>
          {cities.map(city => (
            <option key={city} value={city}>{city}</option>
          ))}
        </select>
      </div>

      <div className='grid grid-cols-1 md:grid-cols-2 gap-6'>
        <div className='shadow-md p-4 bg-white rounded-xl'>
          <h2 className='text-lg font-semibold mb-2'>Temperatura Máxima Média (°C)</h2>
          <ResponsiveContainer width='100%' height={300}>
            <LineChart data={filteredData}>
              <Line type='monotone' dataKey='temp_max_media' stroke='#ef4444' strokeWidth={2} name='Temp Máx Média' />
              <CartesianGrid stroke='#ccc' strokeDasharray='5 5' />
              <XAxis dataKey='date_only' tick={{ fontSize: 12 }} />
              <YAxis tick={{ fontSize: 12 }} />
              <Tooltip />
              <Legend />
            </LineChart>
          </ResponsiveContainer>
        </div>

        <div className='shadow-md p-4 bg-white rounded-xl'>
          <h2 className='text-lg font-semibold mb-2'>Precipitação Total (mm)</h2>
          <ResponsiveContainer width='100%' height={300}>
            <LineChart data={filteredData}>
              <Line type='monotone' dataKey='precip_total' stroke='#3b82f6' strokeWidth={2} name='Precipitação' />
              <CartesianGrid stroke='#ccc' strokeDasharray='5 5' />
              <XAxis dataKey='date_only' tick={{ fontSize: 12 }} />
              <YAxis tick={{ fontSize: 12 }} />
              <Tooltip />
              <Legend />
            </LineChart>
          </ResponsiveContainer>
        </div>
      </div>
    </div>
  );
}

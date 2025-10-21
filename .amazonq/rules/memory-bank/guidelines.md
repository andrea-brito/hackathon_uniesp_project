# Development Guidelines

## Code Quality Standards

### Python Code Formatting
- **Minimal imports**: Use compact import statements (`import os, subprocess, sys`)
- **Concise functions**: Keep functions short and focused on single responsibility
- **Error handling**: Use `subprocess.run()` with return code checking for external processes
- **Path management**: Use `os.path.dirname()` for relative path calculations from `__file__`

### JavaScript/React Formatting
- **ES6+ syntax**: Use modern JavaScript features (arrow functions, destructuring, const/let)
- **Functional components**: Prefer function components over class components
- **Hook patterns**: Use `useState` and `useEffect` for state and lifecycle management
- **Import organization**: Group imports by type (React hooks, external libraries, local components)

### Configuration Files
- **ES modules**: Use `export default` syntax for configuration objects
- **Minimal configuration**: Keep config files simple and focused
- **Standard tooling**: Follow conventional patterns for PostCSS and Tailwind

## Structural Conventions

### File Organization
- **Single responsibility**: Each file handles one primary concern
- **Descriptive naming**: Use clear, purpose-driven file names
- **Consistent extensions**: `.py` for Python, `.jsx` for React components, `.js` for config

### API Design
- **RESTful endpoints**: Use `/api/` prefix for backend endpoints
- **JSON responses**: Return data in JSON format using `jsonify()`
- **Standard HTTP methods**: Use appropriate HTTP verbs for different operations

### Data Flow Patterns
- **Sequential processing**: Chain operations in logical order (ingestion → transforms → analytics)
- **Error propagation**: Use `SystemExit` with return codes for pipeline failures
- **State management**: Use React hooks for component state and loading states

## Implementation Patterns

### Backend Patterns
```python
# Pipeline orchestration pattern
def run_cmd(cmd):
    print('\\n>>>>', cmd)
    r = subprocess.run([sys.executable, '-u', cmd], cwd=BASE)
    if r.returncode != 0:
        raise SystemExit(r.returncode)

# Flask API pattern
@app.route("/api/dados")
def get_dados():
    df = pd.read_json("data/gold/dados_gold.json")
    return jsonify(df.to_dict(orient="records"))
```

### Frontend Patterns
```jsx
// Data fetching pattern
useEffect(() => {
  fetch('http://localhost:5000/api/dados')
    .then((res) => res.json())
    .then((data) => {
      setData(data);
      setLoading(false);
    })
    .catch((err) => {
      console.error('Erro ao carregar dados:', err);
      setLoading(false);
    });
}, []);

// Responsive chart pattern
<ResponsiveContainer width='100%' height={300}>
  <LineChart data={data}>
    <Line type='monotone' dataKey='temp_max_media' stroke='#ef4444' />
  </LineChart>
</ResponsiveContainer>
```

### Styling Conventions
- **Tailwind classes**: Use utility-first CSS with Tailwind
- **Responsive design**: Apply `grid-cols-1 md:grid-cols-2` for mobile-first layouts
- **Color consistency**: Use semantic colors (`text-blue-800`, `bg-gray-50`)
- **Component spacing**: Apply consistent padding and margins (`p-6`, `mb-6`)

## Development Standards

### Error Handling
- **Graceful degradation**: Show loading states and error messages to users
- **Console logging**: Use `console.log` and `console.error` for debugging
- **Process exit codes**: Return appropriate exit codes for pipeline failures

### Performance Considerations
- **Efficient data loading**: Use Parquet format for processed data storage
- **Responsive components**: Implement loading states for async operations
- **Optimized builds**: Use Vite for fast development and production builds

### Documentation Practices
- **Inline comments**: Minimal comments, prefer self-documenting code
- **README instructions**: Provide clear setup and usage instructions
- **Configuration examples**: Include working configuration files as templates
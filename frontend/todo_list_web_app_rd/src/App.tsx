import { BrowserRouter, Routes, Route } from 'react-router-dom';
import ListsPage from './pages/ListsPage.tsx';
import ItemsPage from './pages/ItemsPage.tsx';

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<ListsPage />} />
        <Route path="/list" element={<ItemsPage />} />
      </Routes>
    </BrowserRouter>
  );
}

export default App

import { BrowserRouter, Routes, Route } from 'react-router-dom';
import ListsPage from './pages/ListsPage.tsx';
import ItemsPage from './pages/ItemsPage.tsx';
import Layout from './Layout.tsx';

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route element={<Layout />}>
          <Route path="/" element={<ListsPage />} />
          <Route path="/list" element={<ItemsPage />} />
        </Route>
      </Routes>
    </BrowserRouter>
  );
}

export default App

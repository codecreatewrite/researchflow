import { supabase } from '../lib/supabase'

export default function Dashboard({ user }) {
  const handleLogout = async () => {
    await supabase.auth.signOut()
  }

  return (
    <div style={{ padding: '20px' }}>
      <div style={{ maxWidth: '1200px', margin: '0 auto' }}>
        <header style={{
          display: 'flex',
          justifyContent: 'space-between',
          alignItems: 'center',
          marginBottom: '40px'
        }}>
          <h1>ResearchFlow</h1>
          <div>
            <span style={{ marginRight: '20px' }}>{user.email}</span>
            <button onClick={handleLogout}>Logout</button>
          </div>
        </header>
        
        <div style={{
          textAlign: 'center',
          padding: '60px 20px',
          backgroundColor: '#f5f5f5',
          borderRadius: '8px'
        }}>
          <h2>Welcome to ResearchFlow! 🚀</h2>
          <p>Your dashboard is coming soon...</p>
          <p style={{ color: '#666', marginTop: '20px' }}>
            Next up: PDF upload feature
          </p>
        </div>
      </div>
    </div>
  )
}

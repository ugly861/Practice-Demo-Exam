import axios from 'axios'

export function endSession(navigate, path = '/login') {
    const token = localStorage.getItem('token')
    if (token) axios.post('/api/auth/logout', {}, {headers: {token}}).catch(() => {})
    for (const key of ['token', 'role', 'fio']) localStorage.removeItem(key)
    navigate(path, {replace: true})
}

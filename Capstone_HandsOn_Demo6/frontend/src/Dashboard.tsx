import React, { useState, useEffect } from 'react'
import { Device, DashboardStats } from './types'
import { AddDeviceForm } from './AddDeviceForm'
import { SearchFilters } from './SearchFilters'

const Dashboard: React.FC = () => {
  const [allDevices, setAllDevices] = useState<Device[]>([])
  const [filteredDevices, setFilteredDevices] = useState<Device[]>([])
  const [stats, setStats] = useState<DashboardStats>({
    total: 0,
    online: 0,
    offline: 0
  })
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)
  const [showAddForm, setShowAddForm] = useState(false)
  const [search, setSearch] = useState('')
  const [status, setStatus] = useState('all')
  const [deviceType, setDeviceType] = useState('all')

  // Fetch all devices from API
  const fetchAllDevices = async () => {
    try {
      setLoading(true)
      setError(null)

      const response = await fetch('http://127.0.0.1:8000/devices')

      if (!response.ok) {
        throw new Error(`Failed to fetch devices: ${response.statusText}`)
      }

      const data: Device[] = await response.json()
      setAllDevices(data)

      // Calculate stats from ALL devices (not filtered)
      const total = data.length
      const online = data.filter((d) => d.status === 'online').length
      const offline = data.filter((d) => d.status === 'offline').length

      setStats({
        total,
        online,
        offline
      })

      // Apply current filters
      applyFilters(data, search, status, deviceType)
    } catch (err) {
      const message = err instanceof Error ? err.message : 'An error occurred'
      setError(message)
      console.error('Error fetching devices:', err)
    } finally {
      setLoading(false)
    }
  }

  // Apply filters to devices
  const applyFilters = (
    devices: Device[],
    searchTerm: string,
    statusFilter: string,
    typeFilter: string
  ) => {
    let filtered = [...devices]

    // Apply search filter
    if (searchTerm.trim()) {
      const term = searchTerm.toLowerCase()
      filtered = filtered.filter(
        (d) =>
          d.name.toLowerCase().includes(term) ||
          d.ip_address.toLowerCase().includes(term)
      )
    }

    // Apply status filter
    if (statusFilter !== 'all') {
      filtered = filtered.filter((d) => d.status === statusFilter)
    }

    // Apply device type filter
    if (typeFilter !== 'all') {
      filtered = filtered.filter((d) => d.device_type === typeFilter)
    }

    setFilteredDevices(filtered)
  }

  // Fetch devices on initial load
  useEffect(() => {
    fetchAllDevices()
  }, [])

  // Apply filters when search/status/type changes
  useEffect(() => {
    applyFilters(allDevices, search, status, deviceType)
  }, [search, status, deviceType, allDevices])

  // Handle device added
  const handleDeviceAdded = (newDevice: Device) => {
    setAllDevices([...allDevices, newDevice])
    setShowAddForm(false)
  }

  // Clear all filters
  const handleClearFilters = () => {
    setSearch('')
    setStatus('all')
    setDeviceType('all')
  }

  if (error) {
    return (
      <div className="container">
        <h1>🌐 NetPulse</h1>
        <p className="subtitle">Network Device Inventory Management</p>
        <div className="error">
          <strong>Error:</strong> {error}
        </div>
      </div>
    )
  }

  if (loading) {
    return (
      <div className="container">
        <h1>🌐 NetPulse</h1>
        <p className="subtitle">Network Device Inventory Management</p>
        <div className="loading">Loading devices...</div>
      </div>
    )
  }

  return (
    <div className="container">
      <h1>🌐 NetPulse</h1>
      <p className="subtitle">Network Device Inventory Management</p>

      {/* Statistics Cards */}
      <div className="stats-container">
        <div className="stat-card">
          <h3>Total Devices</h3>
          <div className="value">{stats.total}</div>
        </div>
        <div className="stat-card">
          <h3>Online Devices</h3>
          <div className="value" style={{ color: '#4ade80' }}>
            {stats.online}
          </div>
        </div>
        <div className="stat-card">
          <h3>Offline Devices</h3>
          <div className="value" style={{ color: '#f87171' }}>
            {stats.offline}
          </div>
        </div>
      </div>

      {/* Add Device Button */}
      <div className="action-bar">
        <button
          className="btn-add-device"
          onClick={() => setShowAddForm(true)}
        >
          + Add Device
        </button>
      </div>

      {/* Search and Filters */}
      <SearchFilters
        search={search}
        status={status}
        deviceType={deviceType}
        onSearchChange={setSearch}
        onStatusChange={setStatus}
        onDeviceTypeChange={setDeviceType}
        onClearFilters={handleClearFilters}
      />

      {/* Add Device Form Modal */}
      {showAddForm && (
        <AddDeviceForm
          onDeviceAdded={handleDeviceAdded}
          onClose={() => setShowAddForm(false)}
        />
      )}

      {/* Device Table */}
      {filteredDevices.length === 0 ? (
        <div className="empty">
          {allDevices.length === 0
            ? 'No devices found'
            : 'No devices match your filters'}
        </div>
      ) : (
        <div className="table-container">
          <table>
            <thead>
              <tr>
                <th>Device ID</th>
                <th>Name</th>
                <th>Type</th>
                <th>IP Address</th>
                <th>Status</th>
              </tr>
            </thead>
            <tbody>
              {filteredDevices.map((device) => (
                <tr key={device.device_id}>
                  <td>{device.device_id.substring(0, 8)}...</td>
                  <td>{device.name}</td>
                  <td>{device.device_type}</td>
                  <td>{device.ip_address}</td>
                  <td>
                    <span
                      className={`status-badge status-${device.status}`}
                    >
                      {device.status.charAt(0).toUpperCase() +
                        device.status.slice(1)}
                    </span>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  )
}

export default Dashboard

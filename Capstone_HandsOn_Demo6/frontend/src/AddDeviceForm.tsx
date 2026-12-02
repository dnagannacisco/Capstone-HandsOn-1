import React, { useState } from 'react'
import { Device } from './types'

interface AddDeviceFormProps {
  onDeviceAdded: (device: Device) => void
  onClose: () => void
}

export const AddDeviceForm: React.FC<AddDeviceFormProps> = ({
  onDeviceAdded,
  onClose
}) => {
  const [formData, setFormData] = useState({
    name: '',
    device_type: 'router',
    ip_address: '',
    status: 'online'
  })

  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [success, setSuccess] = useState(false)

  const deviceTypes = ['router', 'switch', 'server']
  const statuses = ['online', 'offline']

  const handleChange = (
    e: React.ChangeEvent<HTMLInputElement | HTMLSelectElement>
  ) => {
    const { name, value } = e.target
    setFormData((prev) => ({
      ...prev,
      [name]: value
    }))
    setError(null)
  }

  const validateForm = (): boolean => {
    if (!formData.name.trim()) {
      setError('Device name is required')
      return false
    }

    if (!formData.ip_address.trim()) {
      setError('IP address is required')
      return false
    }

    // Basic IP validation
    const ipRegex = /^(\d{1,3}\.){3}\d{1,3}$/
    if (!ipRegex.test(formData.ip_address)) {
      setError('Invalid IP address format')
      return false
    }

    if (!deviceTypes.includes(formData.device_type)) {
      setError('Invalid device type')
      return false
    }

    return true
  }

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    setError(null)
    setSuccess(false)

    if (!validateForm()) {
      return
    }

    setLoading(true)

    try {
      const response = await fetch('http://127.0.0.1:8000/devices', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify(formData)
      })

      if (response.status === 409) {
        setError('Device with this name or IP address already exists')
        setLoading(false)
        return
      }

      if (!response.ok) {
        const errorData = await response.json()
        setError(errorData.detail || 'Failed to create device')
        setLoading(false)
        return
      }

      const newDevice: Device = await response.json()
      setSuccess(true)

      // Reset form after success
      setTimeout(() => {
        onDeviceAdded(newDevice)
        setFormData({
          name: '',
          device_type: 'router',
          ip_address: '',
          status: 'online'
        })
        onClose()
      }, 1500)
    } catch (err) {
      const message = err instanceof Error ? err.message : 'An error occurred'
      setError(`Error: ${message}`)
      setLoading(false)
    }
  }

  return (
    <div className="form-overlay">
      <div className="form-container">
        <div className="form-header">
          <h2>Add New Device</h2>
          <button className="close-btn" onClick={onClose}>
            ×
          </button>
        </div>

        {error && <div className="form-error">{error}</div>}
        {success && (
          <div className="form-success">✓ Device added successfully!</div>
        )}

        <form onSubmit={handleSubmit}>
          <div className="form-group">
            <label htmlFor="name">Device Name *</label>
            <input
              type="text"
              id="name"
              name="name"
              value={formData.name}
              onChange={handleChange}
              placeholder="e.g., Chennai-Edge-Router"
              disabled={loading}
              required
            />
          </div>

          <div className="form-group">
            <label htmlFor="device_type">Device Type *</label>
            <select
              id="device_type"
              name="device_type"
              value={formData.device_type}
              onChange={handleChange}
              disabled={loading}
              required
            >
              {deviceTypes.map((type) => (
                <option key={type} value={type}>
                  {type.charAt(0).toUpperCase() + type.slice(1)}
                </option>
              ))}
            </select>
          </div>

          <div className="form-group">
            <label htmlFor="ip_address">IP Address *</label>
            <input
              type="text"
              id="ip_address"
              name="ip_address"
              value={formData.ip_address}
              onChange={handleChange}
              placeholder="e.g., 192.168.80.10"
              disabled={loading}
              required
            />
          </div>

          <div className="form-group">
            <label htmlFor="status">Status</label>
            <select
              id="status"
              name="status"
              value={formData.status}
              onChange={handleChange}
              disabled={loading}
            >
              {statuses.map((status) => (
                <option key={status} value={status}>
                  {status.charAt(0).toUpperCase() + status.slice(1)}
                </option>
              ))}
            </select>
          </div>

          <div className="form-actions">
            <button
              type="button"
              className="btn-cancel"
              onClick={onClose}
              disabled={loading}
            >
              Cancel
            </button>
            <button
              type="submit"
              className="btn-submit"
              disabled={loading || success}
            >
              {loading ? 'Adding...' : 'Add Device'}
            </button>
          </div>
        </form>
      </div>
    </div>
  )
}

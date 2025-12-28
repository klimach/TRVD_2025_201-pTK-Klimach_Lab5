/**
 * Format date to Ukrainian format
 * Example: "27 січ 2025, 14:30"
 */
export function formatDate(dateString) {
  const months = [
    'січ', 'лют', 'бер', 'квіт', 'трав', 'черв',
    'лип', 'серп', 'вер', 'жовт', 'лист', 'груд'
  ]

  const date = new Date(dateString)
  const day = date.getDate()
  const month = months[date.getMonth()]
  const year = date.getFullYear()
  const hours = String(date.getHours()).padStart(2, '0')
  const minutes = String(date.getMinutes()).padStart(2, '0')

  return `${day} ${month} ${year}, ${hours}:${minutes}`
}

/**
 * Get user's initials from first name
 */
export function getInitials(firstName) {
  return firstName ? firstName.charAt(0).toUpperCase() : '?'
}

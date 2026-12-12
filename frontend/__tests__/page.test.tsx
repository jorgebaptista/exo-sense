import { fireEvent, render, screen } from '@testing-library/react'
import { readFileSync } from 'node:fs'
import { join } from 'node:path'
import Home from '../app/page'

// Mock Next.js Image component
jest.mock('next/image', () => ({
  __esModule: true,
  default: ({ src, alt, ...props }: { src: string; alt: string; [key: string]: unknown }) => {
    // eslint-disable-next-line @next/next/no-img-element
    return <img src={src} alt={alt} {...props} />
  },
}))

describe('Home Page', () => {
  it('renders the ExoSense application', () => {
    render(<Home />)
    
    // Check if the page contains ExoSense content
    expect(screen.getByText('ExoSense')).toBeInTheDocument()
    expect(screen.getByText(/All results are simulated/)).toBeInTheDocument()
  })

  it('loads the bundled light curve and labels the simulated result', async () => {
    const originalFetch = global.fetch
    global.fetch = jest.fn(async (path: RequestInfo | URL) => {
      const csv = readFileSync(join(process.cwd(), 'public', String(path)), 'utf8')
      return { ok: true, blob: async () => new Blob([csv]) } as Response
    })
    try {
      render(<Home />)
      fireEvent.click(screen.getByRole('button', { name: /use demo light curve/i }))
      expect(await screen.findByRole('heading', { name: /simulated result/i }, { timeout: 3500 })).toBeInTheDocument()
      expect(global.fetch).toHaveBeenCalledWith('/sample-data/synthetic_light_curve.csv')
    } finally {
      global.fetch = originalFetch
    }
  })

  it('has the upload section', () => {
    render(<Home />)
    
    const uploadText = screen.getByText('Drop your data file here')
    expect(uploadText).toBeInTheDocument()
    
    const analyzeButton = screen.getByText('Analyze for Exoplanets')
    expect(analyzeButton).toBeInTheDocument()
  })
})

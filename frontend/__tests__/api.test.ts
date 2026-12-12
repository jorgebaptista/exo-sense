describe('API origin in production builds', () => {
  afterEach(() => {
    jest.restoreAllMocks();
    jest.resetModules();
  });

  it.each([
    [undefined, 'http://localhost:8000'],
    ['http://localhost:9000', 'http://localhost:9000'],
  ])('uses %s when configured, otherwise the local API', async (url, expected) => {
    jest.replaceProperty(process, 'env', {
      ...process.env,
      NODE_ENV: 'production',
      NEXT_PUBLIC_API_URL: url,
    });

    const { API_BASE_URL } = await import('../lib/api');
    expect(API_BASE_URL).toBe(expected);
  });
});

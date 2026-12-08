import 'next-auth';
import 'next-auth/jwt';

declare module 'next-auth' {
  interface User {
    role?: string;
    track?: string;
    consentAt?: string | null;
  }

  interface Session {
    user: {
      id: string;
      name?: string | null;
      email?: string | null;
      image?: string | null;
      role: string;
      track: string;
      consentAt: string | null;
      /** Sign-in time, epoch seconds (S3). Null on tokens issued before S3. */
      authTime: number | null;
    };
  }
}

declare module 'next-auth/jwt' {
  interface JWT {
    role?: string;
    track?: string;
    consentAt?: string | null;
    authTime?: number;
  }
}

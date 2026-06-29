import React from 'react';
import { StitchWrapper } from '../components/ui/StitchWrapper';

export const Home = () => {
  return (
    <StitchWrapper>
      <div className="flex flex-col items-center justify-center min-h-screen bg-gray-100 dark:bg-gray-900">
        <h1 className="text-4xl font-bold text-gray-800 dark:text-gray-100">
          Welcome to Vibeverse
        </h1>
        <p className="mt-4 text-lg text-gray-600 dark:text-gray-300">
          This is the placeholder home page.
        </p>
      </div>
    </StitchWrapper>
  );
};

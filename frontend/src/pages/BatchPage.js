import React from 'react';
import { Box, Typography, Card, CardContent } from '@mui/material';

function BatchPage() {
  return (
    <Box>
      <Typography variant="h4" gutterBottom>
        Processamento em Lote
      </Typography>
      
      <Card>
        <CardContent>
          <Typography variant="body1">
            Funcionalidade de processamento em lote em desenvolvimento...
          </Typography>
          <Typography variant="body2" color="text.secondary" sx={{ mt: 2 }}>
            Esta página permitirá importar arquivos CSV/Excel com múltiplas
            descrições de materiais para padronização em lote.
          </Typography>
        </CardContent>
      </Card>
    </Box>
  );
}

export default BatchPage;
